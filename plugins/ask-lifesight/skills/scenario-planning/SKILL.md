---
name: scenario-planning
description: "Compare forecasts for up to six advertising budget scenarios using the same marketing mix model, baseline and time horizon. Use for “What happens to revenue if we cut ad spend by 10%, hold it flat or raise it by 20%?” or to compare allocation constraints. For one optimized split or a single-channel change use budget-reallocation."
---
# Scenario planning

Several budgets, one solve, one table: the deltas are the platform's, so the scenarios are comparable.

## When to use
"Compare a cut, a hold and an increase", "show me current versus +20%", "Conservative versus Aggressive at the same budget", "which scenario is the most efficient".

## How
1. `get_workspace_context` if not called this session: the champion model, its KPI and currency. Several champions: ask which model.
2. Confirm the scenarios and the horizon with the member before solving. Every scenario is the member's: never add one they did not ask for.
3. `compare_budget_scenarios` once, with `model_id`, `time_period` (blank takes a quarter, disclosed) and `scenarios`, each with:
   - a `label` in the member's words;
   - a `total_budget` exactly as stated: an amount, or an expression on today's spend ("current -20%", "current", "current +20%"). Every expression resolves against the same platform baseline, which is what makes the scenarios comparable; never work a figure out yourself;
   - a `constraint_type` (the same for all, unless the comparison is between constraint types);
   - `channel_overrides` only when the member named bounds for that scenario.
   It runs every solve itself, aligns them and computes the deltas. Never also run `start_budget_optimisation` per scenario: that solves everything twice.
4. A `needs_input` warning lists what is still open: ask, run nothing until answered.
5. If the member asks why a channel swings across the scenarios: `get_channel_saturation_curves` for that channel with `response_format` `detailed`.
6. Draft, then `check_figures` with the draft before you show it.
7. The member picks one to keep: the budget-reallocation playbook's saving path, `save_budget_plan` with that scenario's inputs.

## Output
Open with the summary card (see How to draw): the finding, each scenario's outcome and efficiency as tiles, the trade-off and the main caveat. Then:

1. Chart: one bar per scenario of the optimised outcome in the model's KPI, efficiency (ROAS, or CPA on a count model) labelled on each bar; a second small-multiple of per-channel spend per scenario on one shared axis.
2. One table, one column per scenario: total spend, the outcome forecast, the efficiency the result carries, the deltas against today, then the per-channel split. N/A where the result has no figure; never `---`.
3. One paragraph on where the scenarios differ and what each assumes (the same model, horizon and bands). Name the trade-off: where extra budget lands on curves past their inflection, the outcome rises less than the spend.
4. Close with next steps: keep one, phase one week by week, test the channel that swings most.

## Refuse
- Adding a scenario the member did not ask for.
- Computing a delta, a ratio or a "return on the extra budget" the compare did not return.
- Calling the largest outcome the best without its efficiency beside it.
- Mixing models or horizons in one comparison.

## Go deeper
- references/scenario-report.md: what the comparison carries, KPI naming, what the scenarios share, how to explain the differences. Read before writing the table.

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
