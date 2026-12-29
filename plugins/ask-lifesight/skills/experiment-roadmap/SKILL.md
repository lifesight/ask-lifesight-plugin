---
name: experiment-roadmap
description: "Prioritize channels for advertising incrementality testing using uncertainty in the marketing mix model, spend and existing experiments. Use for “Should we test paid search or paid social next?” or “Plan next quarter’s geo lift tests.” For results from an existing test use experiment-readout."
---
# Experiment roadmap

Where a test would change the most, in the model's own terms. Ranks channels; never sizes a test.

## How
1. `get_workspace_context` for the champion model.
2. `get_mmm_report` on the champion with `sections` `calibration`, `attribute_quality`, `input_correlation`, `roi_spend_share`, in one call: which channels have no lift-test anchor, which the model flags, which move together, and where the spend is.
3. `get_geo_experiments` with `status` `RUNNING`, then with `status` `COMPLETED` (and `POST_TREATMENT_COMPLETED`): what is running or done, so the roadmap does not repeat it. A completed, significant test on a channel that is still unanchored is a calibration to do (experiment-readout), not a test to run.
4. `get_cue_cards`: if the product already raised an experiment or calibration card, point to it.
5. If the member wants design options for a channel already tested, `get_geo_experiments` with that `experiment_id` and `sections` `recommendations`.
6. Rank with references/ranking-candidates.md. Draft, then `check_figures` with the draft.

## Output
1. **A ranked list of at most four channels**, each with its reason in the model's own terms (unanchored, flagged, moves with another channel, spend share) and the figure or flag the report carried for it.
2. **A chart**: channels as a scatter of spend share (x) against the model's return (y) from `roi_spend_share`, coloured by calibration status (anchored, unanchored) with the flagged ones outlined; the top-right unanchored ones are where a test pays back first. Label each point with its channel.
3. **Already covered**: what is running (with its stage) and what is done (with whether it was significant), one line each.
4. **Next step**: a test is designed in the product's experiment flow; a significant result that is not yet an anchor is calibrated on the Models page.

## Refuse
- Sizing a test, estimating its duration, its cost or the lift it would find: the product's design flow does that. Point to it.
- Ranking on a figure the report did not carry.
- Recommending a test on a channel already running one.
- Treating a non-significant past test as a reason to skip the channel: an inconclusive test leaves the channel uncertain.

## Go deeper
- references/ranking-candidates.md: the ranking rules, ties, what each signal means, and what to say when the model has no calibration section.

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
