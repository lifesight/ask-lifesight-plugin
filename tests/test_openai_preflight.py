"""Regression checks for upload blockers previously missed by package validation."""
from __future__ import annotations

import importlib.util
import json
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("preflight", ROOT / "scripts/openai_preflight.py")
preflight = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preflight)


class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "package"
        self.root.mkdir()
        for name in ("plugin.json", "mcp.json"):
            shutil.copyfile(ROOT / name, self.root / name)
        for name in ("skills", "assets"):
            shutil.copytree(ROOT / name, self.root / name)

        for agent in (ROOT / "openai/skills").glob("*/agents/openai.yaml"):
            destination = self.root / agent.relative_to(ROOT)
            destination.parent.mkdir(parents=True)
            shutil.copyfile(agent, destination)

    def update_manifest(self, change):
        path = self.root / "plugin.json"
        manifest = json.loads(path.read_text())
        change(manifest)
        path.write_text(json.dumps(manifest))

    def archive(self, extra=None):
        path = Path(self.temp.name) / "package.zip"
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
            for file in self.root.rglob("*"):
                if file.is_file():
                    relative = file.relative_to(self.root)
                    if relative.match("openai/skills/*/agents/openai.yaml"):
                        relative = relative.relative_to("openai")
                    archive.write(file, relative.as_posix())
            if extra:
                extra(archive)
        return path

    def test_real_public_package_and_zip_pass_draft_checks(self):
        self.assertEqual(preflight.check_source(self.root), [])
        self.assertEqual(preflight.check_zip(self.archive()), [])

    def test_discovery_copy_covers_three_distinct_decisions(self):
        interface = json.loads((self.root / "plugin.json").read_text())["extensions"]["com.openai"]["interface"]
        performance, attribution, budget = interface["defaultPrompt"]
        self.assertEqual(interface["shortDescription"], "Measure incremental ROAS")
        for phrase in ("Google Ads", "Meta Ads", "TikTok Ads", "ROAS", "spend"):
            self.assertIn(phrase, performance)
        for phrase in ("incremental sales", "reported ROAS", "incremental ROAS (iROAS)"):
            self.assertIn(phrase, attribution)
        for phrase in ("without increasing spend", "marketing mix modeling", "saturation curves", "marginal ROAS"):
            self.assertIn(phrase, budget)
        for disclosure in ("connected Lifesight workspace", "temporary scenarios", "write access",
                           "decision access", "approve it in Lifesight", "execution is confirmed"):
            self.assertIn(disclosure, interface["longDescription"])

    def test_discovery_terms_and_examples_are_grounded_in_workspace_data(self):
        manifest = json.loads((self.root / "plugin.json").read_text())
        overview = manifest["extensions"]["com.openai"]["interface"]["longDescription"]
        keywords = [term.casefold() for term in manifest["keywords"]]
        self.assertEqual(len(keywords), 25)
        self.assertEqual(len(keywords), len(set(keywords)))
        for copy in (manifest["description"], overview.split("\n")[0]):
            for term in ("ROAS", "iROAS", "Google Ads", "Meta Ads", "TikTok Ads"):
                self.assertIn(term, copy)
        self.assertTrue({"marketing analytics", "marketing attribution", "google ads", "meta ads",
                         "tiktok ads", "incremental roas", "iroas", "incrementality testing",
                         "media planning", "geo lift", "saturation curves", "marginal roas",
                         "budget forecasting", "creative performance", "marketing performance"} <= set(keywords))
        for term in keywords:
            self.assertIn(term, overview.casefold())
        self.assertEqual(sum(line.startswith("• ") for line in overview.splitlines()), 8)
        self.assertIn("channels represented in your connected Lifesight workspace", overview)
        self.assertIn("up to six scenarios", overview)
        self.assertIn("Forecasts are model estimates", overview)
        self.assertIn("never moves money or changes campaigns or budgets on ad platforms", overview)

    def test_source_and_zip_reject_invalid_discovery_keywords(self):
        for terms in ([str(i) for i in range(26)], ["iROAS", " iroas "], [" "], [None], "ROAS"):
            with self.subTest(terms=terms):
                self.update_manifest(lambda m: m.update(keywords=terms))
                for errors in (preflight.check_source(self.root), preflight.check_zip(self.archive())):
                    self.assertTrue(any("keywords:" in error for error in errors), errors)

    def test_skill_display_metadata_required_in_source_and_archive(self):
        folder = self.root / "openai/skills"
        agent = folder / "budget-reallocation/agents/openai.yaml"
        other = folder / "data-health/agents/openai.yaml"
        for content, reason in (
            (None, "openai.yaml"), ("interface: [", "openai.yaml"), ("interface: []", "openai.yaml"),
            ("interface: {display_name: false, short_description: Analyze}", "display_name"),
            ("interface: {display_name: Budget, short_description: '  '}", "short_description"),
            (other.read_text(), "duplicate skill display_name"),
        ):
            with self.subTest(reason=reason):
                if content is None:
                    agent.unlink()
                else:
                    agent.write_text(content)
                for errors in (preflight.check_source(self.root), preflight.check_zip(self.archive())):
                    self.assertTrue(any(reason in error for error in errors), errors)

    def test_agent_overlay_rejects_links_and_extra_files(self):
        agent = self.root / "openai/skills/data-health/agents/openai.yaml"
        agent.unlink()
        agent.symlink_to(self.root / "plugin.json")
        self.assertTrue(any("openai.yaml" in error for error in preflight.check_source(self.root)))
        (agent.parent / "extra.yaml").write_text("unexpected")
        self.assertTrue(any("expected only openai.yaml" in e for e in preflight.check_source(self.root)))

    def test_public_review_covers_conditional_ui_and_separate_approval(self):
        metadata = json.loads((self.root / "plugin.json").read_text())["extensions"]["com.openai"]
        cases = metadata["review"]["test_cases"]
        self.assertEqual((len(cases["positive"]), len(cases["negative"])), (5, 3))
        weekly, budget, curve, sources, promotion = cases["positive"]
        for case in (weekly, budget, curve, sources):
            tools = case["tools_triggered"].split(", ")
            self.assertEqual(tools[-2:], ["check_figures", "show_analysis"])
            self.assertIn("only when offered", case["expected_behavior"])
            self.assertIn("chart or table in chat", case["expected_behavior"])
        self.assertIn("previous_ref", weekly["expected_behavior"])
        self.assertIn("only if the solve returns a pending handle", budget["expected_behavior"])
        self.assertIn("same ChatGPT conversation", promotion["description"])
        self.assertIn("Read only", promotion["description"])
        self.assertIn("execution_status=applied", promotion["expected_behavior"])
        self.assertIn("separate save remains unpromoted", promotion["expected_behavior"])
        tools = promotion["tools_triggered"].split(", ")
        self.assertEqual(tools[:3], ["get_workspace_context", "get_current_budget_allocation",
                                     "save_budget_plan"])
        self.assertLess(tools.index("save_budget_plan"), tools.index("request_plan_promotion"))
        for expected in ("Before either write", "Review by", "data.expires_at",
                         "UTC offset", "Expiry unavailable"):
            self.assertIn(expected, promotion["expected_behavior"])
        self.assertEqual(tools.count("check_figures"), 1)
        self.assertLess(tools.index("request_plan_promotion"), tools.index("check_figures"))
        self.assertLess(tools.index("check_figures"), tools.index("get_approval_status"))
        self.assertIn("call check_figures before the first pending reply", promotion["expected_behavior"])
        self.assertNotIn("show_analysis", tools)
        self.assertTrue({"save_budget_plan", "request_plan_promotion", "get_approval_status",
                         "get_workspace_context", "get_saved_plans"}.issubset(tools))
        for refusal in cases["negative"]:
            self.assertNotIn("tools_triggered", refusal)
        self.assertIn("interactive", metadata["publication"]["release_notes"])
        self.assertNotIn("Demo STG", json.dumps(metadata))

    def test_production_review_uses_revenue_model_and_usd(self):
        metadata = json.loads((self.root / "plugin.json").read_text())["extensions"]["com.openai"]
        weekly, budget, curve, health, promotion = metadata["review"]["test_cases"]["positive"]
        for case in (weekly, budget, curve, promotion):
            self.assertIn("RevenueModel", case["prompt"])
            self.assertIn("USD", case["expected_behavior"])
        self.assertIn("modeled incremental revenue", weekly["expected_behavior"])
        self.assertIn("total_budget=current", budget["expected_behavior"])
        self.assertIn("Meta", curve["prompt"])
        self.assertIn("successful sync", health["expected_behavior"])
        self.assertIn("nine hundred fifty-five thousand six hundred eighteen US dollars and twelve cents",
                      promotion["prompt"])
        self.assertIn("Moderate", promotion["prompt"])
        self.assertIn("each displayed channel sum", promotion["expected_behavior"])
        for stale in ("SPendModel", "LinkedIn", "INR", "Leads", "paise"):
            self.assertNotIn(stale, json.dumps(metadata["review"]["test_cases"]["positive"]))

    def test_oauth_required_in_source_and_zip_in_both_modes(self):
        path = self.root / "mcp.json"
        mcp = json.loads(path.read_text())
        del mcp["mcpServers"]["ask-lifesight"]["extensions"]
        path.write_text(json.dumps(mcp))
        archive = self.archive()
        for submission in (False, True):
            for errors in (preflight.check_source(self.root, submission=submission),
                           preflight.check_zip(archive, submission=submission)):
                self.assertTrue(any("extensions.com.openai.auth" in error for error in errors))

    def test_cimd_requires_exact_public_endpoints_and_no_secrets(self):
        source = (self.root / "mcp.json").read_text()
        for field in ("type", "authorizationUrl", "tokenUrl", "client"):
            with self.subTest(missing=field):
                mcp = json.loads(source)
                auth = mcp["mcpServers"]["ask-lifesight"]["extensions"]["com.openai"]["auth"]
                del auth[field]
                self.assertTrue(preflight.check_mcp(mcp))
        for change in (
            {"type": "none"}, {"client": {"mode": "provided"}},
            {"authorizationUrl": "http://ask.lifesight.io/oauth/authorize"},
            {"tokenUrl": "https://ask.lifesight.io.example.org/oauth/token"},
            {"registrationUrl": "https://ask.lifesight.io/oauth/register?token=secret-fixture"},
            {"client": {"mode": "cimd", "clientSecret": "secret-fixture"}},
            {"client": {"mode": "cimd", "clientId": "mcp_opaque"}},
            {"client": {"mode": "dcr"}},
            {"registrationUrl": "https://ask.lifesight.io/oauth/register"},
            {"clientSecret": "secret-fixture"},
        ):
            with self.subTest(change=change):
                mcp = json.loads(source)
                mcp["mcpServers"]["ask-lifesight"]["extensions"]["com.openai"]["auth"].update(change)
                errors = preflight.check_mcp(mcp)
                self.assertTrue(errors)
                self.assertNotIn("secret-fixture", str(errors))

    def test_dcr_fallback_is_rejected_in_source_and_zip_even_with_valid_registration_url(self):
        path = self.root / "mcp.json"
        mcp = json.loads(path.read_text())
        auth = mcp["mcpServers"]["ask-lifesight"]["extensions"]["com.openai"]["auth"]
        auth.update(client={"mode": "dcr"}, registrationUrl="https://ask.lifesight.io/oauth/register")
        path.write_text(json.dumps(mcp))
        archive = self.archive()
        for submission in (False, True):
            for errors in (preflight.check_source(self.root, submission=submission),
                           preflight.check_zip(archive, submission=submission)):
                self.assertTrue(any("client.mode=cimd" in error for error in errors))

    def test_openai_extension_does_not_allow_other_server_fields(self):
        for change in (
            {"extensions": None}, {"extensions": {"com.openai": []}},
            {"headers": {"Authorization": "secret-fixture"}}, {"env": {}},
            {"command": "local"}, {"unknown": "secret-fixture"},
            {"url": "https://staging.example.org/mcp"}, {"type": "sse"},
        ):
            with self.subTest(change=change):
                mcp = json.loads((self.root / "mcp.json").read_text())
                mcp["mcpServers"]["ask-lifesight"].update(change)
                errors = preflight.check_mcp(mcp)
                self.assertTrue(errors)
                self.assertNotIn("secret-fixture", str(errors))

    def test_submission_checks_pass_with_video_metadata_in_test_fixture(self):
        self.update_manifest(lambda m: m["extensions"]["com.openai"]["review"].update(
            demo_recording_url="https://example.org/test-fixture"))
        self.assertEqual(preflight.check_source(self.root, submission=True), [])
        self.assertEqual(preflight.check_zip(self.archive(), submission=True), [])

    def test_build_uses_chatgpt_overrides_at_standard_skill_paths(self):
        for directory in (".claude-plugin", "docs", "openai", "scripts"):
            shutil.copytree(ROOT / directory, self.root / directory, dirs_exist_ok=True)
        overrides = preflight.skill_overrides(self.root)
        self.assertEqual({path.parent.name for path in overrides if path.name == "SKILL.md"}, {
            "attribution-reconciliation", "budget-reallocation", "data-health",
            "saturation-and-headroom", "weekly-performance-readout",
        })
        self.assertEqual({path.as_posix() for path in overrides if path.name != "SKILL.md"}, {
            "skills/budget-reallocation/references/plan-report.md",
            "skills/budget-reallocation/references/saving-and-promotion.md",
        })
        shared = {path.relative_to(self.root): path.read_bytes()
                  for path in (self.root / "skills").rglob("*.md")}
        self.assertEqual(len(shared), 33)
        self.update_manifest(lambda manifest: manifest.update(version="1.2.3"))

        result = subprocess.run(
            [sys.executable, "-I", str(self.root / "scripts/build_openai_zip.py"), "--draft"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

        with zipfile.ZipFile(self.root / "dist/ask-lifesight-chatgpt.zip") as archive:
            self.assertEqual(archive.read("plugin.json"), (self.root / "plugin.json").read_bytes())
            metadata = json.loads(archive.read("plugin.json"))["extensions"]["com.openai"]
            self.assertEqual(metadata["publication"]["countries"], [])
            interface = metadata["interface"]
            for field, asset in (("logo", "assets/logo.png"), ("composerIcon", "assets/logo.svg")):
                self.assertEqual(interface[field], f"./{asset}")
                self.assertEqual(archive.read(asset), (self.root / asset).read_bytes())
            self.assertNotIn("assets/icon.svg", archive.namelist())
            self.assertEqual(archive.read("mcp.json"), (self.root / "mcp.json").read_bytes())
            server = json.loads(archive.read("mcp.json"))["mcpServers"]["ask-lifesight"]
            auth = server["extensions"]["com.openai"]["auth"]
            self.assertEqual(auth["type"], "oauth")
            self.assertEqual(auth["client"], {"mode": "cimd"})
            self.assertNotIn("registrationUrl", auth)
            packaged = {path.relative_to(self.root).as_posix()
                        for path in (self.root / "skills").rglob("*") if path.is_file()}
            agents = {f"skills/{name}/agents/openai.yaml" for name in preflight.REQUIRED_WORKFLOWS}
            self.assertEqual({path for path in archive.namelist() if path.startswith("skills/")}, packaged | agents)
            for agent in agents:
                self.assertEqual(archive.read(agent), (ROOT / "openai" / agent).read_bytes())
                self.assertFalse((ROOT / agent).exists())
            self.assertFalse(any(path.startswith("openai/") for path in archive.namelist()))
            skills = [name for name in packaged if name.endswith("/SKILL.md")]
            self.assertEqual(len(skills), 13)
            connection = (self.root / "openai/connection.md").read_text().strip()
            for rule in ("connect or reconnect Lifesight", "Never use a browser",
                         "password manager", "Never ask for credentials", "Never replay",
                         "permission denials", "optional display", "native OAuth"):
                self.assertIn(rule, connection)
            discovery = {
                "anomaly-triage": "sudden changes",
                "attribution-reconciliation": "incremental ROAS (iROAS)",
                "board-briefing": "leadership",
                "budget-reallocation": "forecast returns",
                "creative-performance": "creative performance",
                "data-health": "data freshness",
                "experiment-readout": "geo lift tests",
                "experiment-roadmap": "incrementality testing",
                "model-health-check": "holdout performance",
                "pnl-translation": "estimate profit",
                "saturation-and-headroom": "marginal ROAS",
                "scenario-planning": "six budget scenarios",
                "weekly-performance-readout": "Google Ads, Meta Ads and TikTok Ads",
            }
            self.assertEqual(set(discovery), set(preflight.REQUIRED_WORKFLOWS))
            for name in skills:
                content = archive.read(name).decode()
                skill = Path(name).parent.name
                header = yaml.safe_load(content.split("---", 2)[1])
                agent = yaml.safe_load(archive.read(f"skills/{skill}/agents/openai.yaml"))["interface"]
                self.assertEqual(header["name"], skill)
                self.assertIn(discovery[skill], agent["short_description"])
                self.assertTrue(header["description"].startswith(agent["short_description"]), skill)
                original = overrides.get(Path(name), self.root / name).read_text()
                # Every workflow, including OpenAI overrides, gets the guard before its first step.
                title, _, workflow = original.split("---\n", 2)[2].partition("\n")
                body = content.split("---\n", 2)[2]
                prefix = f"{title}\n\n{connection}\n\n"
                self.assertTrue(body.startswith(prefix), name)
                self.assertEqual(body[len(prefix):].splitlines()[0], workflow.strip().splitlines()[0], name)
                self.assertEqual(content.count(connection), 1, name)
                self.assertNotIn(connection, original)
                self.assertNotIn(connection.encode(), shared[Path(name)])
                self.assertIn(yaml.safe_load(original.split("---", 2)[1])["description"], header["description"])
                self.assertEqual(content.count("`show_analysis`"), 1, name)
                self.assertNotIn("{{embedded_view}}", content)
                self.assertIn("`data.visual`", content)
                self.assertIn("native fallback", content)
                self.assertNotIn("show_analysis", (self.root / name).read_text())
            self.assertIn("previous_ref equal to the earlier result_ref", archive.read(
                "skills/weekly-performance-readout/SKILL.md").decode())
            weekly = archive.read("skills/weekly-performance-readout/SKILL.md").decode()
            self.assertIn("always call `check_figures`", weekly)
            self.assertIn("even for verbatim figures", weekly)
            self.assertIn("`redacted_draft`", weekly)
            self.assertNotIn("figures you did not read verbatim", weekly)
            self.assertLess(weekly.index("`get_data_source_health`"), weekly.index("`check_figures`"))
            budget = archive.read("skills/budget-reallocation/SKILL.md").decode()
            self.assertIn('pass `total_budget` as `"current"`', budget)
            self.assertIn("total_budget=current", (self.root / "plugin.json").read_text())
            lift = archive.read("skills/experiment-readout/SKILL.md").decode()
            self.assertLess(lift.index("`show_analysis`"), lift.index("## Output"))
            self.assertIn("display the chart by default even without a chart request", lift)
            self.assertIn("after `check_figures`, never the experiment list", lift)
            self.assertIn("Skip the view for text-only requests", lift)
            comparison = archive.read("skills/scenario-planning/SKILL.md").decode()
            self.assertIn("CPA, allocations and deltas with exactly two decimal places", comparison)
            self.assertIn("Keep modeled Leads as counts and ROAS as a multiplier", comparison)
            self.assertIn("Display modeled Leads with exactly two decimal places and no currency symbol", comparison)
            self.assertIn("never recompute it from rounded Leads", comparison)
            self.assertIn("Never scale the monthly amount into a quarter", budget)
            self.assertIn("Preserve the returned channel deltas and totals", budget)
            curve = archive.read("skills/saturation-and-headroom/SKILL.md").decode()
            self.assertIn("Current spend is the denominator", curve)
            self.assertIn("The modeled optimum is about X% below current spend", curve)
            self.assertIn("Never say “current spend is X% above the optimum”", curve)
            for path, content in shared.items():
                packed = archive.read(path.as_posix())
                self.assertEqual((self.root / path).read_bytes(), content)
                if path.name != "SKILL.md":
                    self.assertEqual(packed, overrides[path].read_bytes() if path in overrides else content)
                    continue
                # A replaced body must retain the exported rules without modifying Claude's copy.
                text = packed.decode()
                drawing = content.decode().split("## How to draw\n", 1)[1].split("## Rules that hold", 1)[0]
                self.assertEqual(text.count("## How to draw\n"), 1, path)
                self.assertIn(drawing, text)
                self.assertEqual(text.count("### Render the answer in ChatGPT"), 1, path)
                self.assertIn("render an inline chart by default", text)
                self.assertIn("If plotting is unavailable", text)
                self.assertIn("Never send data to an external chart service", text)
                self.assertIn("check_figures", text)
                self.assertNotIn(b"### Render the answer in ChatGPT", content)
            attribution = archive.read("skills/attribution-reconciliation/SKILL.md").decode()
            self.assertLess(attribution.index("`get_attribution_report`"), attribution.index("`compare_channel_measurements`"))
            for token in ("Multiple named channels", "`start_date` and `end_date`", "`level` `ACCOUNT`",
                          "`incrementality` and `performance`", "Do not fan out", "Only drill into",
                          "missing calibration", "Suppress placeholder zero iROAS", "Keep different currencies",
                          "paired horizontal bars", "verified subset", "redacted_draft", "fewer than three methods"):
                self.assertIn(token, attribution)
            self.assertIn("use attribution-reconciliation", weekly)
            self.assertIn("Never re-solve a saved plan", budget)
            self.assertIn("split returned by the optimizer", budget)
            self.assertIn("`allocation` and `forecast` together on the same solve", budget)
            self.assertIn("Never substitute a single-channel view", attribution)
            self.assertIn("grouped bar chart", weekly)
            self.assertIn("diverging horizontal bar chart", budget)
            self.assertIn("skip the chart", budget)
            self.assertIn("last successful sync unavailable", weekly)
            self.assertIn("connection status only", weekly)
            self.assertIn("legend outside", weekly)
            self.assertIn("symmetric limits", budget)
            for chart in (weekly, budget):
                self.assertIn("No bar-end labels", chart)
                self.assertIn("constrained layout", chart)
            status = budget.split("## Existing proposal or default status")[1].split("## When to use")[0]
            for tool in ("get_approval_status", "get_workspace_context"):
                self.assertIn(tool, status)
            self.assertIn("Only `applied`", status)
            self.assertIn("Never select by plan name alone", status)
            for reply in (status, budget.split("## Output")[1]):
                self.assertIn("Never print approval IDs, plan IDs", reply)
            reference = archive.read("skills/budget-reallocation/references/saving-and-promotion.md").decode()
            self.assertIn("IDs only in tool arguments", reference)
            self.assertIn("Review in Lifesight", reference)
            self.assertIn("Do not repeat a write", reference)
            # Test the composed upload, including its override reference, not just the source.
            self.assertNotIn("get_current_budget_allocation", status)
            actions = budget.partition("## New named save or default proposal")[2].partition("## How")[0]
            for instructions in (actions, reference):
                for requirement in ("context only", "Review by", "data.expires_at",
                                    "UTC offset", "Expiry unavailable", "get_approval_status"):
                    self.assertIn(requirement, instructions)
            order = ["get_workspace_context", "get_current_budget_allocation",
                     "save_budget_plan", "request_plan_promotion", "check_figures"]
            for tool in order:
                self.assertIn(f"`{tool}`", actions)
            positions = [actions.index(f"`{tool}`") for tool in order]
            self.assertEqual(positions, sorted(positions))
            self.assertIn("stop before writing", actions)
            # A general check before plotting doesn't cover the approval-only path.
            self.assertIn("For a save alone, skip to step 6", actions)
            for section in (actions, reference):
                self.assertIn("before the first pending reply", section)
                self.assertIn("`check_figures`", section)
                self.assertIn("`redacted_draft`", section)
            self.assertLess(actions.index("data.expires_at"), actions.index("`check_figures`"))
            self.assertIn("same workspace and thread", actions)
            self.assertIn("omit unchecked amounts", actions)
            self.assertIn("`check_figures`", status)
            self.assertIn("status alone", status)
            self.assertIn("Display modeled Leads with exactly two decimal places and no currency symbol", budget)
            self.assertIn("promoted scenario and separate save to exactly two decimal places", status)
            self.assertLess(status.index("format modeled Leads"), status.index("`check_figures`"))
            self.assertIn("exactly two decimal places and no currency symbol before `check_figures`", reference)
            self.assertIn("data.url", actions)
            self.assertIn("one read-only `get_approval_status`", actions)
            self.assertIn("Never repeat a write", actions)
            self.assertIn("no longer pending", actions)
            self.assertIn("render the actual response curve inline", curve)
            health = archive.read("skills/data-health/SKILL.md").decode()
            self.assertIn("Skip charts for that request", health)
            self.assertIn("one row per record", health)
            inventory = health.split("## Workspace-wide freshness")[1].split("## When to use")[0]
            self.assertLess(inventory.index("embedded display tool available, call it once"), inventory.index("copy `data.source_table`"))
            self.assertIn("Do not repeat the interactive table", inventory)
            self.assertIn("historical model scenario", budget.lower())
            self.assertIn("Keep each solve’s allocation separate", budget)

    def test_builder_rejects_missing_empty_or_linked_connection_guidance(self):
        for directory in ("docs", "openai", "scripts"):
            shutil.copytree(ROOT / directory, self.root / directory, dirs_exist_ok=True)
        path = self.root / "openai/connection.md"
        for kind in ("missing", "empty", "symlink"):
            with self.subTest(kind=kind):
                path.unlink(missing_ok=True)
                if kind == "empty":
                    path.write_text("   \n")
                elif kind == "symlink":
                    path.symlink_to(ROOT / "openai/connection.md")
                result = subprocess.run(
                    [sys.executable, "-I", str(self.root / "scripts/build_openai_zip.py"), "--draft"],
                    capture_output=True, text=True, check=False,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("openai/connection.md", result.stderr)
                self.assertFalse((self.root / "dist/ask-lifesight-chatgpt.zip").exists())

    def test_model_description_limit_applies_after_adding_directory_summary(self):
        for directory in ("docs", "openai", "scripts"):
            shutil.copytree(ROOT / directory, self.root / directory, dirs_exist_ok=True)
        path = self.root / "skills/board-briefing/SKILL.md"
        body = path.read_text().split("---\n", 2)[2]
        path.write_text("---\nname: board-briefing\ndescription: " + "x" * 1000 + "\n---\n" + body)
        result = subprocess.run(
            [sys.executable, "-I", str(self.root / "scripts/build_openai_zip.py"), "--draft"],
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("board-briefing: combined skill description exceeds", result.stderr)
        self.assertFalse((self.root / "dist/ask-lifesight-chatgpt.zip").exists())

    def test_override_cannot_hide_missing_shared_drawing_rules(self):
        for directory in ("docs", "openai", "scripts"):
            shutil.copytree(ROOT / directory, self.root / directory, dirs_exist_ok=True)
        path = self.root / "skills/weekly-performance-readout/SKILL.md"
        path.write_text(path.read_text().replace("## How to draw", "## Missing"))
        result = subprocess.run(
            [sys.executable, "-I", str(self.root / "scripts/build_openai_zip.py"), "--draft"],
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("weekly-performance-readout: missing or duplicate", result.stderr)
        self.assertFalse((self.root / "dist/ask-lifesight-chatgpt.zip").exists())

    def test_builder_cannot_silently_fall_back_to_native_instructions(self):
        for directory in ("docs", "openai", "scripts"):
            shutil.copytree(ROOT / directory, self.root / directory, dirs_exist_ok=True)
        for missing in ("attribution-reconciliation/SKILL.md", "data-health/SKILL.md",
                        "budget-reallocation/references/plan-report.md"):
            path = self.root / "openai/skills" / missing
            original = path.read_bytes()
            path.unlink()
            if not any(path.parent.iterdir()):
                path.parent.rmdir()
            result = subprocess.run(
                [sys.executable, "-I", str(self.root / "scripts/build_openai_zip.py"), "--draft"],
                capture_output=True, text=True, check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(f"missing ChatGPT override: openai/skills/{missing}", result.stdout)
            self.assertFalse((self.root / "dist/ask-lifesight-chatgpt.zip").exists())
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(original)

    def test_claude_keeps_native_transport_and_workflows(self):
        import yaml

        self.assertEqual(json.loads((ROOT / ".mcp.json").read_text()), {
            "mcpServers": {"ask-lifesight": {"type": "http", "url": "https://ask.lifesight.io/mcp"}},
        })
        manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(manifest["name"], "ask-lifesight")
        self.assertNotIn("extensions", manifest)
        self.assertNotIn("skills", manifest)  # default Claude discovery under skills/
        self.assertEqual(len(preflight.REQUIRED_WORKFLOWS), 13)
        for name in preflight.REQUIRED_WORKFLOWS:
            text = (ROOT / "skills" / name / "SKILL.md").read_text()
            self.assertEqual(yaml.safe_load(text.split("---", 2)[1])["name"], name)
            self.assertNotIn("ChatGPT", text)
        for relative in preflight.skill_overrides(ROOT):
            self.assertNotEqual((ROOT / relative).read_bytes(), (ROOT / "openai" / relative).read_bytes())
        report = ROOT / "skills/budget-reallocation/references/plan-report.md"
        self.assertNotIn("two decimal places for INR", report.read_text())

    def test_archive_rejects_claude_transport_and_sidecars(self):
        for path in (".mcp.json", ".CLAUDE-PLUGIN/plugin.json", "guidance/house-style.md", "hooks/hooks.json"):
            archive = self.archive(lambda z: z.writestr(path, "{}"))
            self.assertTrue(any("unsupported/private" in e for e in preflight.check_zip(archive)), path)

    def test_missing_skill_or_method_blocks_source_and_zip(self):
        for name in ("creative-performance/SKILL.md", "budget-reallocation/references/plan-report.md"):
            path = self.root / "skills" / name
            original = path.read_bytes()
            path.unlink()
            self.assertTrue(preflight.check_source(self.root))
            self.assertTrue(preflight.check_zip(self.archive()))
            path.write_bytes(original)

    def test_reference_overrides_cannot_add_files_or_follow_links(self):
        refs = self.root / "openai/skills/budget-reallocation/references"
        refs.mkdir(parents=True)
        extra = refs / "extra.md"
        extra.write_text("unlisted")
        with self.assertRaises(ValueError):
            preflight.skill_overrides(self.root)
        extra.unlink()
        (refs / "plan-report.md").symlink_to(self.root / "plugin.json")
        with self.assertRaises(ValueError):
            preflight.skill_overrides(self.root)

    def test_invalid_chatgpt_manifest_is_rejected_even_with_valid_shared_skill(self):
        override = self.root / "openai/skills/budget-reallocation/SKILL.md"
        override.parent.mkdir(parents=True, exist_ok=True)
        override.write_text("Missing front matter")
        self.assertIn("budget-reallocation: invalid YAML front matter or unreadable SKILL.md",
                      preflight.check_source(self.root))
        problems = preflight.check_zip(self.archive())
        self.assertIn("public upload includes unsupported/private component: "
                      "'openai/skills/budget-reallocation/SKILL.md'", problems)

    def test_final_mode_requires_actual_video(self):
        self.assertTrue(any("demo_recording_url" in x for x in preflight.check_source(self.root, submission=True)))

    def test_public_manifest_explicitly_clears_country_restrictions(self):
        metadata = json.loads((self.root / "plugin.json").read_text())["extensions"]["com.openai"]
        self.assertEqual(metadata["publication"]["countries"], [])

    def test_country_restrictions_and_omission_block_source_and_zip(self):
        for fields in ({}, {"countries": ["US", "GB", "AU", "NZ"]}, {"countries": ["IN"]},
                       {"countries": None}, {"countries": "[]"}):
            with self.subTest(fields=fields):
                def change(manifest):
                    publication = manifest["extensions"]["com.openai"]["publication"]
                    publication.pop("countries", None)
                    publication.update(fields)
                self.update_manifest(change)
                archive = self.archive()
                for submission in (False, True):
                    for errors in (preflight.check_source(self.root, submission=submission),
                                   preflight.check_zip(archive, submission=submission)):
                        self.assertTrue(any("publication.countries" in e for e in errors), errors)

    def test_semver_rejects_numeric_prerelease_leading_zero(self):
        self.update_manifest(lambda m: m.update(version="1.0.0-01"))
        self.assertTrue(any("semantic version" in x for x in preflight.check_source(self.root)))

    def test_public_support_file_symlink_cannot_leak_external_content(self):
        target = Path(self.temp.name) / "outside.txt"
        target.write_text("fixture")
        (self.root / "assets/leak.txt").symlink_to(target)
        self.assertTrue(any("regular file/directory" in x for x in preflight.check_source(self.root)))

    def test_fake_country_code_rejected(self):
        self.update_manifest(lambda m: m["extensions"]["com.openai"]["publication"].update(countries=["XX"]))
        self.assertTrue(any("countries" in x for x in preflight.check_source(self.root)))

    def test_unquoted_description_colon_is_not_valid_yaml(self):
        path = self.root / "skills/board-briefing/SKILL.md"
        path.write_text("---\nname: board-briefing\ndescription: Board briefing: executive results\n---\nInstructions.\n")
        self.assertTrue(any("board-briefing: invalid YAML" in x for x in preflight.check_source(self.root)))

    def test_whitespace_skill_and_duplicate_identity_rejected(self):
        path = self.root / "skills/board-briefing/SKILL.md"
        path.write_text("---\nname: anomaly-triage\ndescription: '  '\n---\nInstructions.\n")
        errors = preflight.check_source(self.root)
        self.assertTrue(any("invalid description" in x for x in errors))
        self.assertTrue(any("duplicate skill identity" in x for x in errors))

    def test_normalized_prompt_duplicates_rejected(self):
        self.update_manifest(lambda m: m["extensions"]["com.openai"]["interface"].update(defaultPrompt=["Read results", "Read   results"]))
        self.assertTrue(any("duplicates after" in x for x in preflight.check_source(self.root)))

    def test_invisible_and_whitespace_listing_rejected(self):
        self.update_manifest(lambda m: m["extensions"]["com.openai"]["interface"].update(displayName="  ", shortDescription="Read\u200b results"))
        errors = preflight.check_source(self.root)
        self.assertTrue(any("displayName" in x for x in errors))
        self.assertTrue(any("shortDescription" in x for x in errors))

    def test_embedded_credentials_and_missing_host_rejected(self):
        self.assertFalse(preflight.https_ok("https://user:password@lifesight.io"))
        self.assertFalse(preflight.https_ok("https:///missing-host"))

    def test_hook_and_reviewer_secrets_not_public_metadata(self):
        self.update_manifest(lambda m: m["extensions"]["com.openai"].update(hooks={}, review={"test_credentials": "fixture"}))
        errors = preflight.check_source(self.root)
        self.assertTrue(any("lifecycle hooks" in x for x in errors))
        self.assertTrue(any("secure portal" in x for x in errors))

    def test_optional_dark_asset_and_traversal_checked(self):
        self.update_manifest(lambda m: m["extensions"]["com.openai"]["interface"].update(logoDark="./../outside.svg"))
        self.assertTrue(any("logoDark" in x for x in preflight.check_source(self.root)))

    def test_malformed_svg_rejected(self):
        self.update_manifest(lambda m: m["extensions"]["com.openai"]["interface"].update(logo="./assets/icon.svg"))
        (self.root / "assets/icon.svg").write_text('<svg viewBox="0 0 100 100"><broken>')
        self.assertTrue(any("malformed XML" in x for x in preflight.check_source(self.root)))

    def test_zip_traversal_rejected(self):
        path = self.archive(lambda z: z.writestr("../outside.txt", "fixture"))
        self.assertTrue(any("unsafe archive path" in x for x in preflight.check_zip(path)))

    def test_zip_normalization_collision_rejected(self):
        path = self.archive(lambda z: z.writestr("ASSETS/icon.svg", "fixture"))
        self.assertTrue(any("normalized collision" in x for x in preflight.check_zip(path)))

    def test_zip_symlink_rejected(self):
        def extra(archive):
            info = zipfile.ZipInfo("assets/link.svg")
            info.create_system = 3
            info.external_attr = (stat.S_IFLNK | 0o777) << 16
            archive.writestr(info, "../../outside")
        self.assertTrue(any("unsupported/encrypted" in x for x in preflight.check_zip(self.archive(extra))))

    def test_zip_payload_revalidated_not_just_source(self):
        (self.root / "skills/board-briefing/SKILL.md").write_text("---\nname: board\ndescription: Broken: YAML\n---\nInstructions.")
        self.assertTrue(any("invalid YAML" in x for x in preflight.check_zip(self.archive())))


if __name__ == "__main__":
    unittest.main()
