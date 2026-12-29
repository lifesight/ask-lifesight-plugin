"""Offline coverage for the directory source, its Claude-only overrides and its archive."""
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
        for path in bundle["SHARED"]:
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

    def test_disallow_openai_sidecars(self):
        (self.folder / "mcp.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "Unexpected or missing"):
            bundle["validate"](self.root)

    def test_reject_runtime_and_workflow_drift(self):
        for name in (*bundle["SHARED"], *bundle["MIA_EXPORT"], "skills/budget-reallocation/SKILL.md"):
            with self.subTest(name=name):
                path = self.folder / name
                original = path.read_bytes()
                path.write_bytes(original + b"\nchanged")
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
