---
name: anomaly-triage
description: "Investigate a drop in ROAS, a spike in ad spend or a change in click-through rate by platform and campaign. Use for “Why did Meta Ads ROAS fall?”, “Did Google Ads stop spending?” or “Why did TikTok Ads spend spike?” Check for missing data before interpreting campaign performance. For a failed sync alone use data-health."
---
# Anomaly triage

Freshness first, then the findings worst first, then what to check. Explain what the figures show
together; never diagnose a cause the data does not carry.

## When to use
"Anything odd in spend this week", "why did TikTok spike", "did any campaign stop spending", "why did
Meta's ROAS drop", "is this a data problem".

## How
1. `detect_spend_anomalies` with `window_days` as the member said ("this week" is the default 7; "the last
   two weeks" is 14; the tool takes 1 to 30). Pass `source` only when the member names one platform, as
   the mart keys it (facebook_ads, google_ads); blank scans every source. Use `response_format` `detailed`
   when you will chart or the member wants every finding (concise caps the list).
2. Read `sources` before any finding. A source marked `stale` has not landed data recently: say so, name
   its last day as returned, and treat it as a pipeline matter, not a campaign anomaly. The scan anchors
   each source on its own latest day, so a stale source's findings describe the period before it went
   quiet.
3. `get_data_source_health` for any stale source, or any source whose finding looks like a gap (spend that
   went silent): its health and last sync turn "spend stopped" into "data stopped" or rule that out.
   Health alone never proves a change is real or explains it.
4. Report the `findings` worst first, as the tool orders them. For each: the kind, the source and (for
   campaign rows) the campaign, the window value against the baseline value, and `change_pct`, labelled by
   their `basis` (see Output). Spend findings carry a `z_score`. Say how many were found
   (`total_findings`) and how many are shown, and how many entities were judged (`entities_judged`).
5. Name the thresholds from the result's `rules`, never from memory.
6. If the member wants corroboration and a finding gives concrete dates: `get_attribution_report` with
   `start_date` and `end_date` over that window and `analyses` `performance` and `pacing` at `level`
   `CAMPAIGNS`. Keep incremental and platform-reported figures apart. Missing coverage is a limit, not
   corroboration.
7. `get_cue_cards`: point to an anomaly card the product already raised rather than repeating it.

## Reading it
- `basis` says what the two values are: `daily_mean` (spend: mean spend per day in the window and in the
  baseline), `window_total` (revenue: the window's total against the baseline's daily mean times the
  window's days, a run rate), `ratio` (ROAS and CTR over each whole period). Never call a window total a
  daily figure.
- A campaign that spent through the baseline and has no rows in the window went silent: that is a finding,
  and the first question is whether the source is stale.
- Read pairs together: a spend drop with a stable ROAS reads differently from a spend drop with a ROAS
  drop. Say what the two show; offer causes (a paused campaign, a budget change, a tracking break) as
  things to check in the console, never as findings.
- No findings: nothing crossed the rules over the window. Say so, and still report the sources' freshness.

## Output
1. **Data issues**: a status table, one row per source with its last day and whether it is stale, a
   status colour per row. Open with it.
2. **Observed changes**: a diverging bar of `change_pct` per finding, worst first, labelled with source,
   campaign and metric; beside it a table of window value against baseline value with the basis. The scan
   returns window and baseline values, not a daily series: draw what it returns, never a day-by-day line
   you would have to invent.
3. **Next checks**: one concrete check per observed change (which campaign or source to open in the
   Lifesight console, what to look for).

## Refuse
Explaining a cause beyond what a read showed; calling a data issue a performance change; reading a stale
source's campaigns as anomalies; calling a platform-reported change incremental; quoting a "typical"
threshold or computing a statistic the scan did not return; retrying a no-data request unchanged.

## Go deeper
- references/reading-findings.md: when a finding's basis, z-score, the rules or a silent source needs
  explaining, or the member asks why something was not flagged.

## How to draw

- Show, then tell. Draw a result with a shape whether or not the member asked: one chart per point, titled with the finding, with two or three sentences around it. A result's `draw` line names the chart. A single figure or a status is a tile or a table, not a chart. Use an artifact where the host makes them.
- Open a plan, scenario, forecast or comparison answer with a summary card: the finding in one line, three or four returned figures as tiles with unit and window, the action, and the main caveat.
- Ask for the detailed response format only on the call whose result you will chart.
- Draw from the result's points or an embedded Lifesight artifact's data. Where they disagree on a unit, follow `provenance` and say so.
- Plot only returned points, labelled exactly as returned with unit and currency, named in the member's words and never by a field name. Never interpolate, extrapolate or label a spot between two points. No generated images: no check can read their figures.
- One unit per axis. A ROAS is a multiplier with no currency; a CPA is per outcome, lower is better. Across orders of magnitude, use a log scale or a panel each, and say which.
- Caption every chart with the model, the window and the tool; `check_figures` covers a chart's figures too. If data is missing, show a table and say what is missing.

## Rules that hold for every step

- Start with `get_workspace_context` if you have not this session: it names the workspaces, the champion model, its KPI, currency and data window, the promoted plan, today's date.
- Quote figures exactly as the tool results give them, with their unit and currency. The server computes totals, shares and deltas where they are given; quote those rather than computing your own.
- A `needs_input` warning is a question to put to the member with the options it lists, never a value to guess. A `no_data` warning is a fact to state, never a reason to call again with the same arguments.
- Before you show figures you did not read verbatim, call `check_figures` with your draft and show its `redacted_draft` if any figure is unverified.
- Every result carries `provenance`: which platform read each figure came from. Name the model and the window once, so the member knows what the figures rest on.

## Presenting Lifesight results in Claude

- Follow the user's format preferences. For rankings, lead with the summary card when the workflow allows it.
- Use the workflow's chart and the result's `draw` hint. Request `response_format` set to `detailed` when available for chart data. In Claude Code, use inline SVG or self-contained HTML when a chart is useful. If the client cannot display it, provide a labeled table.
- For count outcomes such as leads, show marginal cost per outcome instead of marginal ROAS. Name the experiment or model, date window and source tool. Never smooth the returned points.
- Before presenting a draft that quotes figures, run `check_figures` on the draft, including chart values and labels. Respect any redactions in the checked result.
