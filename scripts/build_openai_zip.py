#!/usr/bin/env python3
"""Build and inspect the public portable ZIP; --draft and --submission are explicit.

Requires jsonschema, PyYAML and Pillow. This builds a package, never uploads or submits it.
"""
from __future__ import annotations

import argparse
import importlib.util
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "ask-lifesight-chatgpt.zip"


def chatgpt_skill(shared: Path, selected: Path, guidance: str) -> str:
    """Keep the server-exported drawing rules even when a ChatGPT override replaces the body."""
    drawing = "## How to draw\n"
    rules = "## Rules that hold for every step\n"
    source = shared.read_text(encoding="utf-8")
    body = source if shared == selected else selected.read_text(encoding="utf-8")
    if source.count(drawing) != 1 or source.count(rules) != 1 or body.count(rules) != 1:
        raise ValueError(f"{shared.parent.name}: missing or duplicate drawing/rules boundary")
    _, _, tail = source.partition(drawing)
    instructions, boundary, _ = tail.partition(rules)
    if not boundary or not instructions.strip() or not guidance.strip():
        raise ValueError(f"{shared.parent.name}: missing visual guidance")
    if shared != selected:
        if drawing in body:
            raise ValueError(f"{selected}: drawing rules are supplied by the shared export")
        body = body.replace(rules, drawing + instructions + rules)
    return body.replace(rules, guidance.strip() + "\n\n" + rules)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--draft", action="store_true", help="build for portal draft setup; review materials may be incomplete")
    mode.add_argument("--submission", action="store_true", help="also require final local review metadata; portal/live checks remain separate")
    args = parser.parse_args()
    command = [sys.executable, "-I", str(ROOT / "scripts/check_openai_package.py")]
    if args.submission:
        command.append("--submission")
    check = subprocess.run(command)
    if check.returncode:
        return check.returncode
    spec = importlib.util.spec_from_file_location("openai_preflight", ROOT / "scripts/openai_preflight.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    overrides = module.skill_overrides(ROOT)

    visual_path = ROOT / "openai" / "visuals.md"
    if visual_path.is_symlink() or not visual_path.is_file():
        parser.error("openai/visuals.md must be a regular file")
    guidance = visual_path.read_text(encoding="utf-8")
    # Validate the composition before opening the output archive.
    manifests = {}
    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        relative = path.relative_to(ROOT)
        try:
            manifests[relative] = chatgpt_skill(path, overrides.get(relative, path), guidance)
        except ValueError as exc:
            parser.error(str(exc))

    OUT.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in ("plugin.json", "mcp.json"):
            archive.write(ROOT / name, name)
        for directory in ("skills", "assets"):
            for path in sorted((ROOT / directory).rglob("*")):
                if path.is_file() and "__pycache__" not in path.parts:
                    relative = path.relative_to(ROOT)
                    if relative == Path("assets/icon.svg"):  # Claude's separate marketplace icon
                        continue
                    if relative in manifests:
                        archive.writestr(relative.as_posix(), manifests[relative])
                    else:
                        archive.write(overrides.get(relative, path), relative.as_posix())
    problems = module.check_zip(OUT, submission=args.submission)
    if problems:
        OUT.unlink()
        print("\n".join(f"FAIL {p}" for p in problems))
        return 1
    with zipfile.ZipFile(OUT) as archive:
        count = len(archive.namelist())
    label = "draft" if args.draft else "local review-metadata checked"
    print(f"wrote {OUT.relative_to(ROOT)}: {count} files, {OUT.stat().st_size} bytes; {label}; production/portal checks pending")
    return 0


if __name__ == "__main__":
    sys.exit(main())
