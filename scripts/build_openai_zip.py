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

import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "ask-lifesight-chatgpt.zip"


# Only the portable OpenAI build gets this display contract.
VIEWS = {
    "saturation-and-headroom": "Use the returned channel saturation curve with its observed and modelled points.",
    "budget-reallocation": "Use the completed optimisation allocation with signed changes. Never use a pending handle.",
    "scenario-planning": (
        "Use the completed scenario comparison with matching KPI and currency. "
        "Show every INR amount including CPA, allocations and deltas with exactly two decimal places "
        "in prose and tables. Preserve returned deltas. Keep modeled Leads as counts and ROAS as a multiplier. "
        "Display modeled Leads with exactly two decimal places and no currency symbol in the answer, "
        "tables and fallback charts. Use the returned CPA, never recompute it from rounded Leads."
    ),
    "experiment-readout": (
        "For a lift or significance question, display the chart by default even without a chart request. "
        "Use the selected experiment’s detailed `get_geo_experiments` results after `check_figures`, "
        "never the experiment list. Report uncertainty and the platform’s significance flag for each cell."
    ),
    "weekly-performance-readout": "Pair consecutive full Monday–Sunday MMM spend reports for the same model and currency. Use the later result_ref and version, plus previous_ref equal to the earlier result_ref. Keep outcome metrics in the answer. If either reference is absent use the fallback.",
    "anomaly-triage": "Use returned anomaly findings against their baseline. Preserve severity and period.",
    "attribution-reconciliation": (
        "For an account report use the native fallback with the verified subset of requested rows. "
        "Never substitute a single-channel view for a multi-channel comparison. "
        "For a single channel use the method comparison table. Keep different measurement bases distinct."
    ),
    "board-briefing": "Use the contribution breakdown or a relevant saved plan portfolio and retain the verified executive summary.",
    "creative-performance": "Use the creative spend cells or tactic coverage. Keep qualitative decisions separate from measured performance.",
    "data-health": "Use the complete source health table only. Integration updates are not successful sync times.",
    "experiment-roadmap": "Use the experiment list and statuses. Separate completed tests from proposed work.",
    "model-health-check": "Use the selected model’s diagnostics or model list and preserve the validation caveats.",
    "pnl-translation": "Use the selected saved plan’s scenario economics. When detail is shortened, only use a complete plan_economics table with one row per total_scenarios, check those totals, disclose the cut and omit partial breakdowns. Show cost assumptions separately and never infer profit from revenue alone.",
}


def chatgpt_skill(shared: Path, selected: Path, guidance: str, summary: str, connection: str) -> str:
    """Keep the server-exported drawing rules even when a ChatGPT override replaces the body."""
    drawing = "## How to draw\n"
    rules = "## Rules that hold for every step\n"
    source = shared.read_text(encoding="utf-8")
    body = source if shared == selected else selected.read_text(encoding="utf-8")
    # Give the model the same opening sentence as the directory. Preserve the
    # original routing exclusions and leave the shared Claude sources untouched.
    _, header, instructions_body = body.split("---\n", 2)
    metadata = yaml.safe_load(header)
    metadata["description"] = f"{summary.rstrip('.')}. {metadata['description']}"
    if len(metadata["description"]) > 1024:
        raise ValueError(f"{shared.parent.name}: combined skill description exceeds 1024 characters")
    header = yaml.safe_dump(metadata, allow_unicode=True, sort_keys=False, width=1024)
    # Apply the same connection policy before the first step of shared and overridden skills.
    title, separator, workflow = instructions_body.partition("\n")
    if not title.startswith("# ") or not separator or connection in instructions_body:
        raise ValueError(f"{shared.parent.name}: expected a title and no existing connection guidance")
    body = f"---\n{header}---\n{title}\n\n{connection}\n{workflow}"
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
    if guidance.count("{{embedded_view}}") != 1 or shared.parent.name not in VIEWS:
        raise ValueError(f"{shared.parent.name}: missing embedded view instructions")
    guidance = guidance.replace("{{embedded_view}}", VIEWS[shared.parent.name])
    # Put the display decision before the readout template, including for short significance questions.
    anchor = "## Output\n" if shared.parent.name == "experiment-readout" else rules
    if body.count(anchor) != 1:
        raise ValueError(f"{shared.parent.name}: missing or duplicate output boundary")
    return body.replace(anchor, guidance.strip() + "\n\n" + anchor)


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

    def read_guidance(name: str) -> str:
        path = ROOT / "openai" / name
        if path.is_symlink() or not path.is_file():
            parser.error(f"openai/{name} must be a regular file")
        text = path.read_text(encoding="utf-8").strip()
        if not text:
            parser.error(f"openai/{name} must not be empty")
        return text

    connection = read_guidance("connection.md")
    guidance = read_guidance("visuals.md")
    # Validate the composition before opening the output archive.
    manifests = {}
    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        relative = path.relative_to(ROOT)
        try:
            agent = ROOT / "openai" / relative.parent / module.SKILL_INTERFACE
            summary = yaml.safe_load(agent.read_text(encoding="utf-8"))["interface"]["short_description"]
            manifests[relative] = chatgpt_skill(
                path, overrides.get(relative, path), guidance, summary, connection
            )
        except ValueError as exc:
            parser.error(str(exc))

    OUT.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in ("plugin.json", "mcp.json"):
            archive.write(ROOT / name, name)
        for manifest in manifests:
            relative = manifest.parent / module.SKILL_INTERFACE
            archive.write(ROOT / "openai" / relative, relative.as_posix())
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
