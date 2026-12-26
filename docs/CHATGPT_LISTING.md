# The ChatGPT plugin listing (WP-CG3.1)

The 0.3.4 draft includes OAuth Client ID Metadata Document (CIMD) authentication for the production MCP server.
See [the submission runbook](CHATGPT_SUBMISSION.md) for review materials and portal checks.

What the package for the ChatGPT Plugins dashboard is, where each listing field comes from, the search
terms the directory should match, and what the owner supplies at submission (WP-CG3.4). The plan is
`docs/CHATGPT_DISCOVERY_BUILD_PLAN.md` in the harness repo; nothing here concerns the Claude listing.

## The package

```
uv run --no-project --with jsonschema --with pyyaml --with pillow python -I scripts/build_openai_zip.py --draft
```

runs the local source and final ZIP checks (`scripts/check_openai_package.py`, which needs
`jsonschema`, `PyYAML` and `Pillow`, and fails when a required dependency is missing; `-I` keeps a broken user site out of the way) and
writes `dist/ask-lifesight-chatgpt.zip`:

| Path | What it is | Source |
|---|---|---|
| `plugin.json` | the manifest, the open `agent-plugins.org` 1.0.0 schema with OpenAI's `extensions.com.openai.interface` block | this repo |
| `mcp.json` | the MCP mapping: `ask-lifesight` over streamable HTTP at `https://ask.lifesight.io/mcp` (D-10 as amended 2026-09-23) | this repo |
| `skills/` | thirteen workflow skills (with their references) with valid YAML | shared `skills/` with the specific ChatGPT manifests from `openai/skills/` |
| `assets/logo.png` | Listing logo, 718 × 718 pixels | Lifesight multicolour PNG |
| `assets/logo.svg` | Composer icon, 1024 × 1024 viewBox | Lifesight multicolour vector |

The Claude manifest uses its own `assets/icon.svg`. The ChatGPT ZIP excludes that file.

The ChatGPT builder uses `openai/skills/<name>/SKILL.md` in place of the matching shared skill manifest. It validates those files and writes them under the usual `skills/<name>/SKILL.md` paths in the ZIP. The builder keeps the exported `## How to draw` section once in each of the thirteen workflows and adds `openai/visuals.md` only inside the packaged manifests. The shared `skills/` directory remains the source for Claude.

For each workflow, keep the customer-facing title and summary in
`openai/skills/<name>/agents/openai.yaml`. The builder copies these to
`skills/<name>/agents/openai.yaml` only in the ZIP. The [skill interface fields](https://developers.openai.com/plugins/deploy/submission-errors)
are `interface.display_name` and `interface.short_description`. They are separate from the skill identifier
and routing instructions in `SKILL.md`. The local checks require unique titles and nonempty single-line
summaries for all thirteen workflows.

Check the original review prompts in fresh chats. Expect weekly spend bars, a budget change chart and a response curve with a table for each. Verify the full source table, the separate approval link and the three refusal paths. For eligible connections, the MCP server supplies the read-only `show_analysis` tool and its embedded resource. The ZIP contains the instructions. If a verified view is unavailable, keep the grounded chart or table in the conversation. Verify an actual embedded render separately from fallback behavior.

Left out on purpose: `.claude-plugin/`, `.mcp.json`, `server.json`, `hooks/`, `guidance/`, `docs/`, `README.md`
(Claude Code, the MCP Registry and this repo's own readers). A ZIP carrying app references (`apps` or an
`.app.json`) or lifecycle hooks cannot be submitted (submission page, read 2026-10-02): `mcp.json` is the one
route to the server, and the checker refuses a package with either. The schemas the checker validates against
are vendored in `scripts/schemas/` from `https://agent-plugins.org/schemas/1.0.0/` (byte-identical to the live
copies on 2026-10-02).

## The listing fields, with their limits

Read from `developers.openai.com/plugins/deploy/submission` and `/plugins/build/plugins` on 2026-10-02.

| Field | Limit | Value | Count |
|---|---|---|---|
| `displayName` | 30 | Lifesight | 9 |
| `shortDescription` | 30 | Measure ROI, optimize budgets | 29 |
| `longDescription` | 4000 | measurement use cases, workspace access, scratch scenarios and chart previews, named save, and human approval for promotion | see the checker's output |
| `developerName` | 80 | Lifesight LLC | 13 |
| `category` | one of the dashboard's titles | Data & Analytics | |
| `capabilities` | 20, each 120 | six grouped capabilities from the assistant-only profile | |
| `defaultPrompt` | 3, each 128 | three starters for budget reallocation, incremental sales versus reported ROAS, and channel saturation | |
| `websiteURL`, `supportURL`, `privacyPolicyURL`, `termsOfServiceURL` | HTTPS, 1024 | `https://lifesight.io/mcp/`, `https://lifesight.io/contact-us/`, `https://lifesight.io/privacy-policy/`, `https://lifesight.io/terms-of-service/` | |
| `logo` | square, 48 px or more | `./assets/logo.png` | |
| `composerIcon` | square, 48 px or more | `./assets/logo.svg` | |
| `brandColor` | | `#1b3a5c` | |

The overview opens with the decision a marketer can explore using an existing workspace.

> See what your marketing really earns and decide where your next advertising dollar should go.

Eight examples in the overview illustrate questions about returns, budgeting, creative tactics, experiments and reporting. The three starter prompts remain separate. Google Ads, Meta Ads and TikTok Ads are examples of channels already represented in an authorized workspace. The plugin uses Lifesight data and leaves campaign management to the ad platforms.

The subtitle is limited to 30 characters. The verified developer identity determines the directory byline.

The root `description` and the `longDescription` are the plugin's portable identity: the directory is shared by
ChatGPT and Codex, so neither names a host (the checker refuses "ChatGPT", "Claude" or "Codex" in either).

The copy rules the guidelines state and the checker holds: no "MCP" or "Plugin" in the name; no pricing,
subscription, trial, tier, fee, discount or promotional-offer language ("promotion" is the product's word for
making a plan the workspace default and appears once, in the sentence OpenAI requires); nothing that steers the
model toward this plugin or against another (best, recommended, official, rather than, instead of); no digit at
all in the listing copy (model-visible prose is not provenance); no tab or control character; every `keywords`
entry present in the description; a valid semantic version in `plugin.json`.

## The search terms (for CG3.6's post-listing search check)

`keywords` in `plugin.json`, each also present in the description (the checker asserts it): marketing mix
modeling, MMM, media mix modeling, incrementality, causal attribution, geo lift experiments, budget optimisation,
budget optimization, budget reallocation, saturation, diminishing returns, ROAS, marginal ROI, marginal ROAS,
attribution, marketing measurement, spend anomalies, data health, marketing analytics, marketing attribution,
Google Ads, Meta Ads, TikTok Ads, incremental ROAS, marketing effectiveness, advertising spend,
budget forecasting, creative performance and marketing performance.

After publication, check directory results separately from conversational recommendations. Record the query,
account context and whether the response includes a working Lifesight listing or Connect card.

## What the owner supplies at submission (CG3.4), not in this package

The submission itself, step by step with every input and attestation, is `docs/CHATGPT_SUBMISSION.md`. Since CG3.4
the manifest carries the five positive and three negative review cases (`extensions.com.openai.review`, taken from
the harness's selection eval), the commerce declaration and the release notes; the items below stay the owner's.

- Confirm the Data & Analytics category and global availability in the imported listing.
- Keep `extensions.com.openai.publication.countries` set to `[]`. OpenAI preserves the previous
  targeting when this field is omitted. An empty array clears the publisher's country restrictions.
  The Lifesight preflight enforces this in the manifest and the ZIP.
- The reviewer's test account on the populated test workspace (EXT-2) and the video walkthrough, whose URL goes
  into `extensions.com.openai.review.demo_recording_url` (`--submission` on the checker refuses a package without
  it). The eight test cases are in the manifest already and read-only in the dashboard once uploaded.
- The privacy page's content against OpenAI's five topics (categories of personal data, purposes, recipients,
  retention timelines, controls) plus one sentence each on what the host receives, what Lifesight stores and
  what it never receives; the URL exists today, the content is the owner's.
- The domain-verification token into the gateway's `OPENAI_APPS_CHALLENGE_TOKEN` (CG2.2).
- The repo names `Apache-2.0` in three manifests and carries no LICENSE file (pre-existing on the Claude side);
  a licence is a public contract, so adding the file is the owner's.
- A re-upload after any change to metadata or skills needs a new ChatGPT version in `plugin.json`. Version the Claude package independently.

## Findings recorded here

- ~~The Claude side (`.mcp.json`, `server.json`) still names `https://mcp.lifesight.io/mcp`~~ **CLOSED,
  verified 2026-10-06:** `.mcp.json`, `mcp.json`, `server.json`'s `remotes` and the README's install
  section all name `https://ask.lifesight.io/mcp`. The old 1.0 host appears nowhere in this repository
  except in this note. `server.json` DOES still say version 0.1.0 while the Claude manifest says 0.3.0 and the OpenAI package says 0.3.4
  (the registry entry was published at 0.1.0) — that half of the finding stands, and it is the Claude
  listing build's change, not this one; the ChatGPT checker validates its own manifest independently.
- Three skills quote member utterances and argument formats with figures ("Meta says 4x", "what if I cut 10%",
  "+20%"). They are inputs, not platform figures, and they ship to Claude Code already; whether to reword them
  figure-free is a Claude-visible decision for that build.
- Scheduled tasks: the old builder appended an unverified ChatGPT scheduling promise. Version 0.2.1 removes
  it. Scheduling is not advertised until actual execution is verified.
- Check the Claude distribution separately with `claude plugin validate --strict .`. Check the shared
  skills against MIA with `python scripts/export_plugin_skills.py --check <plugin-checkout>` in MIA.
  The ZIP builder substitutes four OpenAI skill manifests and two budget references only in the archive.
  Uploading that ZIP does not release the Claude package or change the listed connector.
