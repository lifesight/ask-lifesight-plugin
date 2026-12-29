---
name: experiment-readout
description: "Interpret incrementality test results from geo lift and time-based experiments. Use for “Did our last lift test drive incremental sales?”, test and control comparisons, statistical significance, interim findings or MMM calibration. For reported versus incremental ROAS across channels use attribution-reconciliation. For which channel to test next use experiment-roadmap."
---
# Experiment readout

The experiment's record first, then its result, then what it means for the model.

## How
1. `get_geo_experiments` with `name` (part of it is enough) or `experiment_id`; filter by `status`, `kind` or `channel` as the platform names them (Meta and Facebook are different names: when one finds nothing, try the other). The list carries no results: never quote a lift from it. If several match, list them and ask.
2. `get_geo_experiments` with the `experiment_id`, `response_format` `detailed` and `sections` `results`, `lift_over_time`, `pre_period_fit`, `control_markets`. Add `progress` while it is live, `power_curve` when the result is not significant, `secondary_fit` when the member asks about a secondary KPI.
3. Read the record before the result (references/reading-the-record.md): why it was run, what it was designed on, where it stands, why it failed.
4. Read the result (references/reading-the-results.md): which measurement the rows are, the lift, the flag, treatment against post-treatment.
5. If the member asks whether to calibrate, follow references/calibrating-the-model.md (`get_mmm_report` with `sections` `calibration`).
6. Draft, then `check_figures` with the draft.

## Reading it in brief
- A failed experiment carries the platform's own `failed_reason`: say it failed and why, in plain words, and do not read the report again.
- A live experiment: lead with its stage and the day count. While in treatment the rows are an interim read: call them interim and provisional, never the experiment's result. With no measurement yet there is no lift to report: say the lift has not been measured, never that there is none.
- `lift_pct` is the lift in percent; lead with it. `significant` is the platform's flag at p under 0.05, whatever the experiment's own alpha: quote the p-value beside it.
- Not significant is a result: the test was inconclusive. Report the estimate with the p-value, never as an established lift and never as proof of no effect.
- What the interval bounds is not confirmed, and a primary row's interval does not always contain its estimate. Never describe it as a confidence range or quote a confidence level.
- Once a post-treatment measurement exists, the rows are post-treatment and `treatment_results` are the treatment read. Report both; never merge them into one "the lift was".
- A secondary KPI's row always names the first cell: never report it as a cell's or a channel's result.

## Output
1. **The record line**: the experiment, its channel and KPI, why it was run (only if the record carries a hypothesis), its status, and the treatment dates as returned.
2. **The lift, per cell**: a dot with its interval for each cell, the zero line marked, the dot coloured by the platform's significance flag, each labelled with the lift and p-value as returned. Primary KPI first; secondary KPIs in a panel of their own.
3. **Lift over time**: the chart is the product's; you see only how many points each cell has. Point the member to it, say its start and end markers may not line up with the experiment's dates, and never describe its shape.
4. **Markets**: the test markets and the control markets with their weights as fractions, saying the control is a weighted blend, not an untreated group, and that the listed weights need not add to one.
5. **What it means**: one line for the channel's measured return, and whether it is a case for calibration.
6. **Not established**: what the test did not measure.

## Refuse
- Calling a non-significant result a lift, or proof of no effect.
- Describing the interval as a confidence range, or giving it a confidence level.
- Reading an interim result as final, or merging treatment and post-treatment reads.
- Extrapolating the lift to spend levels the test did not run.
- Quoting a figure from the list rather than the report; inventing a hypothesis the record does not carry.
- Estimating a fit error, a total or a minimum detectable effect the platform did not return.

## Go deeper
- references/reading-the-record.md: the record's fields, live and failed experiments, measurements and stages.
- references/reading-the-results.md: rows per cell, significance, intervals, secondary KPIs, the design sections (power curve, pre-period fit, control markets, recommendations).
- references/calibrating-the-model.md: when a result should become a calibration anchor on the champion model.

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
