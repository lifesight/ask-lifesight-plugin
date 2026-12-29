---
name: weekly-performance-readout
description: "Create a weekly marketing performance report across paid search, paid social and other channels in a Lifesight marketing mix model (MMM). Use for “How did my ads perform last week?” Compare spend, modeled contributions and ROI for the latest two complete weeks and flag stale data. For reported ROAS versus incremental ROAS use attribution-reconciliation."
---
# Weekly performance readout

The summary card first (the finding, the channels that moved, one action, the main caveat), then the other caveats, what moved and what to watch. Two reads, never a computed trend.

## How
1. `get_workspace_context`: the champion model, its KPI and currency, the data window, the promoted plan, `today`. If the data window ends before last week, say so first: the model cannot describe days it has not seen, and the readout covers the last weeks the model does see (say which).
2. `get_data_source_health`: a source that is stale or failing makes its channel's movement a data issue, not a performance change. Say which before reading anything as a trend.
3. `get_mmm_report` on the champion with `sections` `contributions`, `incremental_revenue`, `roi_spend_share`, `platform_spend`, twice: `start_date`/`end_date` for the last full week, then the week before (ISO dates from `today`, inside the model's data window). The two reads are how the compare is grounded; quote each week's figures, and a change only where the reads carry it.
4. `detect_spend_anomalies` with `window_days` 7: an anomaly is a line in the readout, not a conclusion.
5. `get_cue_cards`: what the product already flags. Point to a card; do not repeat it.
6. Draft, then `check_figures` with the draft: a week-on-week line restates two reads and is the first place an unverified figure appears.

## Reading it
- A section that came back `unavailable` is named, never read as zero.
- Figures are in the model's KPI and currency. On a count model (leads, sign-ups) the outcome is a count with no currency, and efficiency is a cost per outcome, lower is better.
- `incremental_revenue` is what the model attributes to the channel; `platform_spend` is what was spent. Spend is not incrementality: never answer "what did X drive" with spend.
- One week is noise-prone: a move is a move, never a trend. Two weeks of reads cannot show a trend either.
- Read references/weekly-signals.md when a channel moved and the member asks why, or when the reads disagree with an anomaly or a card.

## Output
1. **The summary card** (see How to draw): the week's finding, the channels that moved most as tiles, the one action, and the main caveat. Any further caveat follows the card: stale sources, a data window that ends early, unavailable sections.
2. **This week**: a paired horizontal bar per channel, last week against the week before, for the KPI the model measures, ranked by last week, each bar labelled with its figure and unit as returned. Then at most five lines, one per channel that moved, each with both weeks' figures, the unit and the window.
3. **Watch**: anomalies and the product's open cards, one line each, pointing to the card.
4. **Next**: one action the member could take in the product (a plan, a test, a data fix), named by its playbook (budget-reallocation, experiment-roadmap, data-health).

## Refuse
- Ranking channels by a figure the report did not carry.
- Calling a one-week change a trend, or explaining a move by a cause no read showed.
- A figure without its unit and window; a week-on-week change the reads do not support.
- Reading a stale source's movement as performance.

## Go deeper
- references/weekly-signals.md: how to tell a data issue, an anomaly and a modelled move apart, and which follow-up read settles each.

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
