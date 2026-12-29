---
name: model-health-check
description: "Assess whether a marketing mix model (MMM) is reliable enough for media planning. Use for “Can I trust this model to allocate ad spend?”, holdout accuracy, collinearity, model readiness or calibration against lift tests. For last week’s channel results use weekly-performance-readout."
---
# Model health check

A verdict on the model, section by section, in the product's own terms. Reports; never promotes.

## How
1. `get_workspace_context`, then `list_mmm_models` with `include_challengers` true: which model is the champion, how many challengers exist, each one's KPI and data window. If the member names a model, use it; if they ask about "the new model" and several challengers exist, list them and ask which.
2. `get_mmm_report` on that model with `sections` `accuracy`, `backtests`, `calibration`, `attribute_quality`, `input_correlation`, in one call. A section the platform could not answer comes back `unavailable` in its slot with its `error_message`: name it, and never treat the whole read as failed.
3. `get_geo_experiments` with `status` `COMPLETED`: which channels have a finished lift test the model could be anchored on.
4. `get_cue_cards`: if the product already raised a "review diagnostics and promote" or "read out and calibrate" card for this model, point to it rather than repeating it.
5. Draft, then `check_figures` with the draft.

## Reading the sections
- `accuracy` is the fit over the training window. `backtests` is the holdout: how the model predicts weeks it did not see. Plan on the holdout.
- Judge MAPE, NRMSE and accuracy, the `accuracy` section's fit metrics as the Models page grades them, only against the product's fit-health bands; the holdout (`backtests`) has no band and is reported as returned. The `accuracy` section carries them already graded in `fit_health`: quote its `bands`, its `verdict` and anything in `not_graded`, and grade nothing yourself. references/fit-health-bands.md explains the bands. They are the only thresholds there are: never a "typical" or "industry" one, and a metric with no band is reported without a verdict.
- `calibration` names the channels anchored by a lift test. An unanchored channel's return is fitted, not measured.
- `attribute_quality` is the model's own flag per channel: why the optimiser is cautious on it. It is not the attribution module.
- `input_correlation`: channels that move together cannot be told apart by the model. Say which pairs, as returned.

## Output
1. **A verdict line**: fit for planning, use with care, or not yet, with the one reason that decides it.
2. **A scorecard table**, one row per check (MAPE, NRMSE, accuracy, the holdout accuracy, calibration, attribute quality, collinearity): the figure or flag as returned, the band it falls in, and pass, warn or outside both bands. A check that came back unavailable is a row that says so.
3. **Charts** where the result carries the series: holdout actual against predicted as two lines with the holdout window shaded; channels as a bar of calibration status (anchored or not), the flagged ones highlighted.
4. **What would raise confidence**: a lift test on a named unanchored channel with a large share of spend (experiment-roadmap), or calibrating on a significant test that already ran.
5. Name the model, its KPI and its data window once.

## Ready to promote
When the question is whether a trained, unpromoted challenger is ready, read the same sections on the challenger and compare them, row by row, with the champion's. Say what the diagnostics support. Promotion is a governed human action on the Models page: never say a model was or will be promoted.

## Refuse
- Grading the model on a metric the report did not carry, or on a threshold that is not the product's.
- A verdict that hides an unavailable section.
- Calling a fitted, unanchored return measured.
- Promoting, or implying promotion.

## Go deeper
- references/fit-health-bands.md: the Models page's bands for MAPE, NRMSE and accuracy, and how to word a verdict on them.
- references/sections-and-boundaries.md: which report section answers which question, and the confusions to avoid (modelled ROI against platform ROAS, reporting against acting).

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
