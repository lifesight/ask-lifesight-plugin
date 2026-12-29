"""Offline coverage for the directory source, its Claude-only overrides and its archive."""
import json
from pathlib import Path
import runpy
import shutil
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
bundle = runpy.run_path(str(ROOT / "scripts/build_claude_bundle.py"))


class ClaudeBundleTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for path in ("skills", ".claude-plugin", bundle["SOURCE"]):
            shutil.copytree(ROOT / path, self.root / path)
        for path in (*bundle["SHARED"], bundle["VISUALS"]):
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, self.root / path)
        self.folder = self.root / bundle["SOURCE"]

    def test_archive_is_standalone_and_reproducible(self):
        version, files = bundle["validate"](self.root)
        output = bundle["build"](self.root)
        self.assertIn(version, output.name)
        with zipfile.ZipFile(output) as archive:
            self.assertEqual(archive.namelist(), sorted(files))
            for path, data in files.items():
                self.assertEqual(archive.read(path), data)
        self.assertEqual(output.read_bytes(), bundle["build"](self.root).read_bytes())

    def test_discovery_metadata_preserves_title_and_highlights_incremental_roas(self):
        _, files = bundle["validate"](self.root)
        manifest = json.loads(files[".claude-plugin/plugin.json"])
        self.assertEqual(manifest["displayName"], "Lifesight Marketing Measurement & Budget Optimization")
        keywords = manifest["keywords"]
        self.assertEqual(len(keywords), len(set(keywords)))
        self.assertTrue({"incremental-roas", "iroas", "reported-roas", "incrementality-testing",
                         "cross-channel-roas", "causal-attribution", "marketing-mix-modeling"} <= set(keywords))

        path = "skills/attribution-reconciliation/SKILL.md"
        attribution, _ = bundle["parse_skill"](files[path], path)
        for entry in (manifest, attribution):
            with self.subTest(name=entry["name"]):
                opening = entry["description"].split(".", 1)[0].lower()
                for term in ("reported roas", "incremental roas", "iroas", "google ads", "meta ads", "tiktok"):
                    self.assertIn(term, opening)

    def test_distinct_measurement_intents(self):
        _, files = bundle["validate"](self.root)
        for skill, terms in {
            "weekly-performance-readout": ("weekly", "attribution-reconciliation"),
            "experiment-readout": ("geo lift", "statistical significance"),
            "saturation-and-headroom": ("marginal roas", "diminishing returns"),
        }.items():
            with self.subTest(skill=skill):
                path = f"skills/{skill}/SKILL.md"
                meta, _ = bundle["parse_skill"](files[path], path)
                for term in terms:
                    self.assertIn(term, meta["description"].lower())

    def test_all_skills_carry_drawing_rules_without_startup_files(self):
        with zipfile.ZipFile(bundle["build"](self.root)) as archive:
            self.assertFalse(any(name.startswith(("hooks/", "guidance/")) for name in archive.namelist()))
            skills = [name for name in archive.namelist() if name.endswith("/SKILL.md")]
            self.assertEqual(len(skills), 13)
            for name in skills:
                with self.subTest(name=name):
                    body = archive.read(name).decode()
                    self.assertEqual(body.count("## How to draw"), 1)
                    self.assertEqual(body.count("## Presenting Lifesight results in Claude"), 1)
                    for rule in ("summary card", "response_format", "check_figures", "labeled table",
                                 "marginal cost per outcome", "inline SVG", "Plot only returned points"):
                        self.assertIn(rule, body)

    def test_reject_missing_visual_guidance(self):
        path = self.folder / "skills/weekly-performance-readout/SKILL.md"
        path.write_bytes(path.read_bytes().removesuffix((self.root / bundle["VISUALS"]).read_bytes()))
        with self.assertRaisesRegex(ValueError, "Missing Claude visualization"):
            bundle["validate"](self.root)

    def test_reject_implicit_and_declared_hooks(self):
        hooks = {"SessionStart": []}
        path = self.folder / "hooks/hooks.json"
        path.parent.mkdir()
        path.write_text(json.dumps({"hooks": hooks}))
        with self.assertRaisesRegex(ValueError, "Unexpected or missing files"):
            bundle["validate"](self.root)
        path.unlink()
        for path in (self.folder / ".claude-plugin/plugin.json", self.root / ".claude-plugin/marketplace.json"):
            with self.subTest(manifest=path):
                original = path.read_text()
                data = json.loads(original)
                entry = data["plugins"][0] if "plugins" in data else data
                entry["hooks"] = hooks
                path.write_text(json.dumps(data))
                with self.assertRaisesRegex(ValueError, "Unexpected"):
                    bundle["validate"](self.root)
                path.write_text(original)

    def test_disallow_openai_sidecars(self):
        (self.folder / "mcp.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "Unexpected or missing"):
            bundle["validate"](self.root)

    def test_reject_runtime_and_workflow_drift(self):
        for name in (*bundle["SHARED"], *bundle["MIA_EXPORT"], "skills/budget-reallocation/SKILL.md"):
            with self.subTest(name=name):
                path = self.folder / name
                original = path.read_bytes()
                # Change the exported body while preserving the Claude guidance.
                path.write_bytes(original.replace(b"## Output", b"changed\n## Output", 1)
                                 if name.endswith("/SKILL.md") else original + b"\nchanged")
                with self.assertRaisesRegex(ValueError, "changed|drift"):
                    bundle["validate"](self.root)
                path.write_bytes(original)

    def test_missing_skill_or_reference(self):
        for name in ("skills/creative-performance/SKILL.md", "skills/data-health/references/fixing-a-source.md"):
            with self.subTest(name=name):
                path = self.folder / name
                data = path.read_bytes()
                path.unlink()
                with self.assertRaisesRegex(ValueError, "missing files"):
                    bundle["validate"](self.root)
                path.write_bytes(data)

    def test_reject_unmodified_descriptions(self):
        path = "skills/weekly-performance-readout/SKILL.md"
        shutil.copyfile(self.root / path, self.folder / path)
        with self.assertRaisesRegex(ValueError, "Claude description"):
            bundle["validate"](self.root)

    def test_reject_redirected_marketplace(self):
        path = self.root / ".claude-plugin/marketplace.json"
        path.write_text(path.read_text().replace("./plugins/ask-lifesight", "./"))
        with self.assertRaisesRegex(ValueError, "marketplace target"):
            bundle["validate"](self.root)


if __name__ == "__main__":
    unittest.main()
