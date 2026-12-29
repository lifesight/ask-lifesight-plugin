"""Validate the Claude marketplace folder and package only its contents for local review."""
import hashlib
import json
from pathlib import Path
import re
import zipfile

import yaml

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "plugins/ask-lifesight"
SHARED = {".mcp.json", "assets/icon.svg"}
VISUALS = "docs/claude-visuals.md"
# MIA exports ahead of the root skill snapshot. Hash skill bodies without frontmatter.
MIA_EXPORT = {
    "skills/data-health/SKILL.md": "3ca4d53500b0e325b64843d72b873648e89c2fd5950e0e9eb0eeb0d6605f8ed3",
    "skills/data-health/references/fixing-a-source.md": "d203912fe9a124c2b30bb019830b943a8168c627304b85d66fee9f51d09ffa43",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def parse_skill(data, path):
    header, sep, body = data.partition(b"\n---\n")
    require(header.startswith(b"---\n") and sep and body.strip(), f"Invalid skill {path}")
    return yaml.safe_load(header), body


def validate(root):
    folder = root / SOURCE
    files = {}
    require(not folder.is_symlink() and not folder.parent.is_symlink(), "Linked plugin folder")
    for path in folder.rglob("*"):
        require(not path.is_symlink(), f"Symlink in plugin: {path}")
        if path.is_file():
            files[path.relative_to(folder).as_posix()] = path.read_bytes()

    skills = {p.relative_to(root).as_posix() for p in (root / "skills").glob("*/SKILL.md")}
    refs = {p.relative_to(root).as_posix() for p in (root / "skills").glob("*/references/*.md")}
    require(len(skills) == 13 and len(refs) == 20, "Expected 13 skills and 20 references")
    expected = SHARED | skills | refs | {"README.md", ".claude-plugin/plugin.json"}
    require(files.keys() == expected, f"Unexpected or missing files: {files.keys() ^ expected}")
    for name in SHARED:
        require(files[name] == (root / name).read_bytes(), f"Shared file changed: {name}")
    require(json.loads(files[".mcp.json"]) == {"mcpServers": {"ask-lifesight": {
        "type": "http", "url": "https://ask.lifesight.io/mcp"}}}, "Unexpected MCP configuration")

    manifest = json.loads(files[".claude-plugin/plugin.json"])
    market = json.loads((root / ".claude-plugin/marketplace.json").read_bytes())
    entry, = market["plugins"]
    require(market["name"] == "lifesight" and entry["source"] == "./" + SOURCE
            and entry["category"] == "marketing", "Unexpected marketplace target")
    require(manifest["name"] == "ask-lifesight" and re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]),
            "Invalid plugin identity or version")
    for key in ("name", "displayName", "version", "description", "keywords", "repository", "license"):
        require(entry[key] == manifest[key], f"Marketplace mismatch: {key}")
    require("hooks" not in entry, "Unexpected marketplace hooks")
    require(manifest.get("network") == {"hosts": ["ask.lifesight.io"]}
            and not {"mcpServers", "hooks", "skills", "extensions"}.intersection(manifest),
            "Unexpected plugin runtime overrides")
    require({"roas", "marketing-performance", "google-ads", "meta-ads", "tiktok-ads"}
            <= set(manifest["keywords"]), "Missing discovery terms")

    # Anthropic reads the GitHub folder directly. Check the same inline guidance
    # in every skill before comparing the original workflow with its MIA export.
    visuals = b"\n" + (root / VISUALS).read_bytes()
    require(visuals.strip(), "Missing Claude visualization guidance")
    descriptions = set()
    for path in sorted(skills | refs):
        current = files[path]
        baseline = (root / path).read_bytes()
        if path in skills:
            meta, current = parse_skill(current, path)
            old, baseline = parse_skill(baseline, path)
            require(meta.keys() == old.keys() == {"name", "description"}
                    and meta["name"] == Path(path).parent.name, f"Skill identity changed: {path}")
            desc = meta["description"]
            require(isinstance(desc, str) and 0 < len(desc.strip()) <= 1024
                    and desc != old["description"] and desc not in descriptions,
                    f"Missing or duplicate Claude description: {path}")
            descriptions.add(desc)
            require(current.endswith(visuals), f"Missing Claude visualization guidance: {path}")
            current = current.removesuffix(visuals)
            require(b"## How to draw\n" in current and b"## Output\n" in current,
                    f"Missing workflow drawing or output instructions: {path}")
            if meta["name"] == "attribution-reconciliation":
                for term in ("marketing performance", "roas", "google ads", "meta ads", "tiktok"):
                    require(term in desc.lower(), f"Missing attribution term: {term}")
            for ref in re.findall(r"references/[\w.-]+\.md", current.decode()):
                require(str(Path(path).parent / ref) in refs, f"Broken reference in {path}: {ref}")
        if path in MIA_EXPORT:
            require(hashlib.sha256(current).hexdigest() == MIA_EXPORT[path], f"MIA drift: {path}")
        else:
            require(current == baseline, f"Workflow drift: {path}")
    return manifest["version"], files


def build(root):
    version, files = validate(root)
    output = root / "dist" / f"ask-lifesight-claude-{version}.zip"
    output.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(output, "w") as archive:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED)
    return output


if __name__ == "__main__":
    print(build(ROOT))
