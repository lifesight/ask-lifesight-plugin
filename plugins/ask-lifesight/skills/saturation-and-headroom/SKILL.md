---
name: saturation-and-headroom
description: "Chart marginal ROAS, saturation and diminishing returns using marketing mix model response curves. Use for “What would the next dollar of ad spend earn?”, “How much more can I spend on Google Ads?” or “Is Meta Ads saturated?” For lead models show marginal cost per lead. For a full budget split use budget-reallocation."
---
# Saturation and headroom

Read the channel's curve, draw it, and place the channel among the others. No budget, no solve.

## How
1. `get_workspace_context` for the champion model and the channel's spelling (pass a channel by the names the context lists, or as the console labels it).
2. `get_channel_saturation_curves` for the channel on that model with `response_format` `detailed` (concise carries no curve points). Pass `target_roas` only if the member named one. One call per channel the member asked about.
3. Read the result before you write anything (see "Reading the curve" below). Read references/reading-the-curve.md when the cap is null with a note, the model counts an outcome rather than revenue, or the member asks about the curve's shape, the Hill ceiling or weekly figures.
4. `get_mmm_report` with `sections` `marginal_roas` on the same model, to rank the channel's marginal return against the other channels'.
5. If the member asks what the channel would get at a given budget, that is a solve: `start_budget_optimisation` (budget-reallocation), never a point read off the curve.
6. Draft, then `check_figures` with the draft before you show any figure you did not copy verbatim.

## Reading the curve
- `past_inflection` compares today's spend (the `operating_point`) with the `inflection_point`, where the next unit returns the most. Past it is diminishing returns: each further unit returns less than the one before. It is not saturation and never on its own a reason to cut spend.
- The `inflection_point` is null when the curve has none: relay `inflection_note`, never place one yourself.
- The `operating_point` carries the marginal return at the end of the curve period: marginal ROAS on a revenue model, marginal CPA (spend per outcome, lower is better) on a count model. The `optimized_point` is the same read at the model's own optimised spend.
- The saturation cap is the spend where the next unit stops earning the target return. A cap of null comes with a note (the return stays above the target to the end of the curve, or a count model has no return target): relay the note, never a cap of your own.
- Headroom (`headroom_spend` and the per-week and percent figures beside it) is spend to the model's optimum, negative past it, as `headroom_note` defines it. It is room on the curve, not growth a budget would deliver.
- Past `sampled_to` the platform repeats the last response because it sampled no further: never call that flat run saturation or a ceiling.
- The curve is the champion solution's point estimate. It carries no uncertainty band; say so if asked.
- A section or point that is `unavailable` is stated as unavailable, never read as zero.

## Output
With two or more channels, open with the summary card (see How to draw), then the curves.

1. **The curve.** Spend (x) against outcome (y) from `curve_points`. Mark the operating point, the optimised point, the inflection point and the saturation cap where the result carries them, each labelled with its value as returned. Shade the stretch from today's spend up to the optimised point as headroom when today's spend is below it, the stretch past the inflection as diminishing returns (not saturation), and anything past `sampled_to` as outside the data. Several channels: one small-multiple panel each, same axes where the units match. Caption: the model, the curve period, the currency.
2. **Three sentences.** Where the channel sits (before or past the inflection), its marginal return at today's spend, and the headroom as returned with its unit.
3. **A ranked bar** of the marginal return across channels from the `marginal_roas` section (marginal ROAS, or marginal CPA on a count model: lower is better), this channel highlighted.
4. One sentence of advice the figures support, and the next step (a solve, a lift test) if the member wants a number for a budget.

If the result carries no points, say so and show the marked points as a table.

## Refuse
- Reading a point off the curve yourself. Drawing the returned points is fine; labelling a spot between them with a figure is not. What a channel would get under a budget comes from `start_budget_optimisation`.
- Turning headroom into a recommended spend figure the result did not carry.
- Calling diminishing returns saturation, or the flat run past `sampled_to` a ceiling.
- Describing an uncertainty band the curve does not have.

## Go deeper
- references/reading-the-curve.md: the cap's note, count models, the Hill ceiling and weekly figures, the curve period, and what the curve can and cannot answer.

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
