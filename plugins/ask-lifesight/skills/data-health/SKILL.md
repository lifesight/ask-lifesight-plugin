---
name: data-health
description: "Check ad platform data freshness, missing marketing data and sync failures in Lifesight. Use for “Why is TikTok Ads missing from my report?”, “When did Meta Ads last sync?” or “Is my Google Ads data up to date?” Distinguish stale sources from unchecked ones. For spend anomalies on a healthy feed use anomaly-triage."
---
# Data health

Every source's state, then the one that matters, then what its gap dulls downstream and what to do
first.

## When to use
"Is the data fresh", "is the Meta connector working", "why is Google missing from the report", "did the
sync run", "why did fewer rows land yesterday", "what breaks if this source stays down".

## How
1. `get_data_source_health` with no argument: every source with its `health`, one of live (data
   flowing), stale (connected, but its data stopped on `last_data_day`), attention (a member must act:
   auth error, failed sync, transformation error), setup (authorised, not yet flowing) or paused, and how
   many `needs_attention`. The summary names any source whose data could not be checked.
2. For the source the member named, or each source in attention or stale: `get_data_source_health` with
   `integration` (a name such as Meta resolves in the same call; the summary gives the id). It returns the
   `sync_runs` newest first with the rows each landed, the `last_successful_sync` and the
   `last_failed_sync` with its `error_code`. Use `response_format` `detailed` for every run (concise keeps
   the latest five).
3. `get_workspace_context`: the champion model's data window against `today`. A model whose window ends
   long before today was trained on older data than the sources hold.
4. If the member asks what depends on a broken source: `list_mmm_models` for the champion's data window,
   and `get_saved_plans` for the plans on that channel.
5. `get_cue_cards`: connector cards the product already raised ("connector is down", "fewer rows than
   usual"). Point to the card; do not repeat it.

## Reading it
- A broken source does not stop the models or the promoted plan: they keep working on the last good data,
  and the gap widens every day it stays broken. Say which channel the source feeds.
- Fewer rows than usual: put the latest run's `total_rows` beside the earlier runs returned, both figures
  as returned. If the source reports healthy, the shortfall is upstream of the sync (the ad platform's own
  data), not a pipeline failure.
- A stale source dulls attribution and anomaly reads first (they read recent days); the model feels it
  only at its next training.

## Output
1. A status table, one row per source: name, category, health with a status colour (live green,
   attention red, stale and setup amber, paused grey), last day of data, last successful sync. Sources in
   attention first, then stale.
2. For a source the member asked about: a bar of rows landed per sync run, oldest to newest, the short
   run marked; the last failure's error code and detail as returned.
3. **Gaps**: each source in attention or stale, what it means for which reads, and **What to do first**
   for each (see the reference).

## Refuse
Saying the data is fine when a source's health was not returned, or its data was not checked; guessing when a sync will run or when a
token expires (the platform does not expose expiry: answer with the current state); inventing an
expected row count or a baseline; claiming to reconnect, retry or remap anything (those happen in the
product).

## Go deeper
- references/fixing-a-source.md: when a source is in attention, setup or paused, or the member asks what
  to do or what stops working downstream.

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
