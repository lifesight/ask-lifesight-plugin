---
name: board-briefing
description: "Prepare a one-page executive report on quarterly marketing performance, channel contributions and incremental outcomes. Use for a board briefing, a CMO update or “How should I explain marketing ROI to our CEO?” For financial details of a saved budget plan use pnl-translation."
---
# Board briefing

One page, five statements, every figure from a read, no jargon.

## When to use
"A page for the board", "the exec update on marketing", "what do I tell leadership", "summarise marketing for the quarterly review".

## How
1. `get_workspace_context` if not called this session: the champion model, its KPI, currency and data window, the promoted plan, `today`.
2. `get_mmm_report` for the champion with `sections` `contributions`, `incremental_revenue`, `roi_spend_share`, over the last full quarter inside the model's data window (`start_date` and `end_date` as ISO dates). A window past the model's data end returns no data: use the window the model has, and say which.
3. `get_saved_plans`: which plan is promoted and what it proposes; then with its `plan_id` for the totals.
4. `get_geo_experiments` with `status` COMPLETED: one proof point from a test, if there is one; then with that `experiment_id` and `sections` `results` for its lift and significance (the list carries no results).
5. `get_cue_cards`: anything the product flags that leadership should hear (a broken source, a stale model).
6. Draft, then `check_figures` with the draft before you show it.

## Output
1. KPI tiles across the top, at most four, each a returned figure with its unit and window: what marketing drove, the efficiency, the planned spend, the tested lift.
2. At most five statements, one sentence each, each with one figure as returned, in this order: what marketing drove; where the return is highest; where spend and return diverge; what the plan in force changes; what was proven by test.
3. One chart: a ranked bar of return by channel, or spend share against return share as paired bars; titled with the finding, not the metric.
4. **Caveats**: the model's window, any section the report could not produce, a stale plan, a test that was not significant.

## Refuse
- Jargon: say "incremental revenue" (on a count model, the outcome by name: "incremental leads") and explain it once; never iROAS, mROAS or adstock unexplained.
- A figure without its unit and window.
- A forecast stated as an outcome, or a target stated as a forecast.
- A comparison, growth rate or year-over-year figure the reads did not carry.
- A non-significant test presented as proof.

## Go deeper
- references/one-page-format.md: the statement templates, translating model terms for leadership, what each read can and cannot support. Read before drafting.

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
