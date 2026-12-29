# Ask Lifesight for Claude and ChatGPT

Use [Lifesight MCP](https://docs.lifesight.io/docs/lifesight-mcp) to explore marketing mix models
(MMM), causal attribution, geo experiments, budgets, data health and creative performance.
Your assistant interprets the results that Lifesight returns for your workspace. Check the
model, coverage dates, units, currency and warnings before acting on a forecast or estimate.

| Connect your workspace | Setup instructions |
| --- | --- |
| **[Connect Lifesight in ChatGPT][chatgpt]** | [ChatGPT setup guide](https://docs.lifesight.io/docs/setup-guide-chatgpt) |
| **[Add Lifesight to Claude][claude]** | [Claude setup guide](https://docs.lifesight.io/docs/lifesight-connector-claude) |

[chatgpt]: https://chatgpt.com/plugins/plugin_asdk_app_6b28cc0eb5e881919f1018edb5ed4c73
[claude]: https://claude.com/marketplace/plugins/lifesight

[Try example prompts](https://docs.lifesight.io/docs/mcp-prompt-library)

## ChatGPT

Open [Lifesight in ChatGPT][chatgpt] and select **Connect**.
You can also find Lifesight under **Plugins** in ChatGPT.
Sign in to Lifesight, choose an active workspace you belong to and review the requested access.
Then ask “Which Lifesight workspace am I in, and what dates does my model cover?”
Your workspace administrator must allow ChatGPT. A connection does not create a trial.

Eligible workspaces can display interactive results. If a chart is unavailable, ask for the
returned figures in a table. The plugin uses a defined set of workspace tools. For methodology
and documentation, visit the [Help Center](https://docs.lifesight.io/).

### Building the plugin for review

The ChatGPT plugin ZIP contains `plugin.json` (the open agent-plugins manifest with OpenAI's
`extensions.com.openai.interface` block), `mcp.json` (the server at `https://ask.lifesight.io/mcp`), the
thirteen skills with their references and the brand assets. `uv run --no-project --with jsonschema --with pyyaml --with pillow python -I scripts/build_openai_zip.py --draft`
runs local package and ZIP checks and writes `dist/ask-lifesight-chatgpt.zip` for the Plugins dashboard.
Publisher listing notes and submission procedures are maintained internally.

## Install in Claude

Open [Lifesight in the Claude marketplace][claude] and select **Add to Claude**.
Follow the prompts to sign in to Lifesight, choose a workspace and review the requested access.

The directory connector provides access to the tools in your workspace. The
[Claude plugin](plugins/ask-lifesight/README.md) packages 13 guided workflows for
the same connection. For Claude Code, run the following commands.

```
/plugin marketplace add lifesight/ask-lifesight-plugin
/plugin install ask-lifesight@lifesight
```

On the first call, sign in to Lifesight in your browser and review the permissions.
Workspace membership and administrator settings determine what the connection can access.

If you installed the plugin in Claude chat or Cowork and still need to connect, open the
plugin's **Connectors** tab and connect to `https://ask.lifesight.io/mcp`.
The skills below work in chat, Cowork and Claude Code. If you use only the connector,
the available MCP prompts depend on the server configuration and your client.

| | Skills | House-style hook | Connector |
|---|---|---|---|
| Chat (claude.ai, Claude Desktop) | Yes | Ignored | Plugin's Connectors tab |
| Cowork | Yes | Yes | Plugin's Connectors tab |
| Claude Code | Yes | Yes | Connects on first call |

For headless use (CI, the Agent SDK), mint a personal access token in the console (Settings,
MCP) and send it as `Authorization: Bearer pat_...`; tokens last 90 days and are revoked from
the same page.

## Try it

Start with your active workspace. Comparisons depend on the model, dates and sources available.

| Ask | What happens |
|---|---|
| “Show the response curve for [channel] and flag scale caveats.” | `get_channel_saturation_curves` returns available curve data and operating points. |
| “Optimise [amount and currency] for a quarter with Moderate constraints. Compare with the current allocation.” | `start_budget_optimisation` returns a result or a handle to check. Confirm dates and assumptions before comparing. |
| “Does the lift evidence agree with the model for paid social?” | `compare_channel_measurements` compares available measurements and identifies gaps. |

## What it can do

Start every session with `get_workspace_context`: the workspaces you hold and the active one,
the champion models with their KPI, currency and data window, the promoted plan, today's date.
`switch_workspace` moves the connection; every tool also takes `workspace_id` for one call.

| You ask | Tool |
|---|---|
| What drives revenue, how each channel contributed, ROI and spend share, marginal ROAS, accuracy, backtests, calibration | `get_mmm_report` |
| How far a channel can scale before returns fall | `get_channel_saturation_curves` |
| What is running now, measured incrementally: pacing, top creatives, incrementality against platform-reported figures | `get_attribution_report` |
| Why the model, the causal read, the platform and the last lift test disagree on a channel | `compare_channel_measurements` |
| What a geo experiment found | `get_geo_experiments` |
| How to split a budget, what a scenario would return | `start_budget_optimisation`, `get_budget_optimisation`, `compare_budget_scenarios` |
| What plans exist and what the promoted one proposes | `get_saved_plans`, `get_current_budget_allocation` |
| Save a plan by name (scope `lifesight.write`) | `save_budget_plan` |
| Request a new proposal for the workspace default and check execution after approval (scope `lifesight.decide` for the request) | `request_plan_promotion`, `get_approval_status` |
| Is the data fresh, what looks odd in spend | `get_data_source_health`, `detect_spend_anomalies` |
| Which figures in a draft the tool results actually produced | `check_figures` |
| How creatives perform by tactic and asset type, as the model judges them | `get_creative_performance` |
| What the product already flags for this workspace | `get_cue_cards` |

The [generated tool reference](docs/TOOLS.md) describes the shared catalog. ChatGPT has its
own consent descriptions, annotations and response fields. Use the tool definitions shown
by the connected client for its exact contract.

## Skills

Thirteen workflows, one skill each, loaded when the question matches: weekly performance
readout, budget reallocation, scenario planning, model health check, saturation and headroom,
attribution reconciliation, experiment readout, experiment roadmap, anomaly triage, board
briefing, P&L translation, data health, creative performance. Each names the tools in order, the
output shape, how to draw the result and what Claude refuses to do (invent a budget, average two
measurements, call a one-week change a trend), with the deeper method in `references/` files
Claude reads only when a step needs them.

The Claude marketplace installs the self-contained [plugin folder](plugins/ask-lifesight/).
It has its own descriptions and references. The root `skills/` tree remains the shared
export baseline for the original root package and the ChatGPT build. The listed Claude connector
uses the server configured at `https://ask.lifesight.io/mcp`. Its server-side playbooks
depend on the deployment configuration and client support. The ChatGPT plugin ZIP includes
all thirteen skills and twenty references even when server playbook discovery is disabled.
The build overlays the manifests and references under `openai/skills/` at their matching
archive paths. Every packaged skill inherits the shared drawing section and the ChatGPT
rendering instructions in [openai/visuals.md](openai/visuals.md). The build leaves Claude's
files, hooks, OAuth negotiation and version alone.

### Validate and package Claude

Run from the repository root with Python 3.10+ and PyYAML installed.

```sh
python -I tests/test_claude_bundle.py
python -I scripts/build_claude_bundle.py
claude plugin validate --profile directory --strict plugins/ask-lifesight
claude plugin validate --strict .claude-plugin/marketplace.json
```

The ZIP in `dist/` is for local review. Use the GitHub folder `plugins/ask-lifesight`
for directory submission. The folder must contain its own files because Claude installs
it on its own. Preserve the Claude descriptions when refreshing workflow bodies and
references from the shared export. The Claude data-health workflow and its method include
the newer MIA checks for stale and unchecked sources. Verify these against the upstream
playbook before updating the pinned checksums. Keep the server, hook and chart guidance
in sync with the root package.

## House style

The plugin loads a short house style into every Claude Code and Cowork session
([guidance/house-style.md](guidance/house-style.md), through a `SessionStart` hook): draw a chart
wherever a result has a shape, open a plan, scenario or comparison with a summary card (the
finding, three or four figures as tiles, the action and the caveat), ask the tools for `detailed`
results so there is something to draw, and the chart each kind of question gets (saturation
questions always get the response curve with its inflection point, operating point, optimum and
cap marked and the headroom shaded). Charts plot only what the results carry, labelled with the
values as returned and named in your words, never by a field name. The server's results also
carry a `draw` line naming the chart for that result, so clients without the hook still get the
instruction where it applies. It applies only to answers that use Ask Lifesight, and your
own instructions win over it.

In chat (claude.ai and Claude Desktop) plugin hooks are ignored, so the house style does not
load there; the skills still do. To get the house style in chat, paste the same file into a
Project's instructions or your profile preferences.

## Saving and promoting budget plans

- With Read (`lifesight.read`), `switch_workspace` changes the active workspace for later
  calls and `send_feedback` records feedback on an existing Ask Lifesight answer you own.
- With Read, `start_budget_optimisation` and `compare_budget_scenarios` can create temporary
  scenarios and remove superseded ones in the same thread. Some tools also store chart previews.
- With Write, `save_budget_plan` saves a named plan visible to workspace members. It reuses
  a matching reviewed allocation or optimises again. The workspace default stays unchanged.
- With Decide, `request_plan_promotion` runs a fresh optimisation. Review this separate
  proposal in Lifesight because the allocation can differ from the saved plan. Approval starts
  execution. Check `get_approval_status` for `execution_status=applied` and verify the current
  default. No ad-platform budgets, campaigns or payments are changed.
- Workspace policy and user consent both apply. If ChatGPT requests more access, review
  the permissions before continuing. An administrator can restrict either action.

## Limits

- One optimisation at a time per connection; a solve answers inline within about 20 seconds,
  otherwise you get a handle to read (`get_budget_optimisation`).
- A result is cut to fit the transport (about 40,000 characters of payload); the `warnings`
  say what was cut and how to narrow (a section, a window, a filter, `response_format`
  `concise`). The product shows all of it.
- `check_figures` checks up to 300 figures against the last 20 successful results of the
  connection's thread.
- Rate limits, enforced by the Lifesight gateway (token buckets; a request over the limit is
  `429` and Claude retries after a moment):
  - tool calls: 10 per second, bursts of 20, per member in a workspace (each connection has its
    own bucket, separate from the product's);
  - before a call is authenticated: 5 per second, bursts of 20, per source address;
  - the sign-in and token endpoints (connect, refresh): 5 per second, bursts of 10, per source
    address.
- A connection stays signed in while you use it: its token lives 1 hour and refreshes itself,
  and the connection lapses only after 30 days without use (then Claude asks you to sign in
  again). It keeps the workspace you switched to for as long as it stays connected. A personal
  access token lives 90 days. Disconnecting a client in Lifesight (Settings, Claude & MCP)
  revokes its access within a minute. These sign-in rules are separate from how long records
  are kept (see Privacy).

## Privacy

Lifesight checks your access for each workspace request. Tool activity can produce audit
records, saved results and chart previews. Audit records are not a transcript of your chat.
Only share the details needed for the analysis.

The [Privacy Policy](https://lifesight.io/privacy-policy/) sets a two-year retention period
for stored connector threads and audit records. Lifesight processes figure-check drafts and
draft-containing responses transiently. The call audit retains metadata and an argument digest.
Disconnecting stops future access without deleting existing records or results already
shared with your assistant provider. For access or deletion requests, contact
[privacy@lifesight.io](mailto:privacy@lifesight.io).

## Disable, uninstall and disconnect

Use your assistant's plugin controls to disable or remove the plugin. In Claude Code, run
`claude plugin disable ask-lifesight@lifesight` or `claude plugin uninstall ask-lifesight@lifesight`.
A separately authorized connection can remain active after removal. To revoke its access,
open **Settings → Claude & MCP** in Lifesight and disconnect the relevant client.

## Changelog

- Claude 0.4.0 (candidate) packages the 13 skills separately, improves marketing performance
  and ROAS discovery, and distinguishes stale feeds from sources that could not be checked.

- 0.3.0 (unreleased): the skills re-exported from the server's playbooks: thirteen (creative
  performance added), each with `references/` for the deeper method and the shared drawing rules
  (a summary card first, headroom shaded on the response curve, one unit per axis, a log scale
  across orders of magnitude, labels in the member's words); marginal return read as a cost per
  outcome on count KPIs such as leads; model fit graded against the fit-health bands. The house
  style aligned with the same rules. `docs/TOOLS.md` regenerated from the production surface
  (22 tools); the README no longer lists tools that surface does not serve.
- 0.2.1: the ChatGPT package: seven skill descriptions containing colons quoted, the stale
  read-only review wording removed, model forecasts described as estimates.
- 0.2.0: the house style, loaded at session start; the saturation skill draws the
  response curve from `detailed` results; the investigation tools under their current names.
- 0.1.0 (2026-09-18): first release for the parallel window: 28 tools, 12 skills and prompts,
  OAuth through the console login, personal access tokens.
