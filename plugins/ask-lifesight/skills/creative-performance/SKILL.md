---
name: creative-performance
description: "Analyze advertising creative performance by tactic and asset type using spend and modeled returns where available. Use for “Which paid social creatives should I scale?”, “Should I refresh video or image ads?” or “Does prospecting outperform retargeting?” For individual ad attribution use attribution-reconciliation."
---
# Creative performance

Read the model's tactic list and its Incrementality tab, say where the numbers come from, then group the cells by what the model says to do with them.

## When to use
"How are our creatives doing", "should we scale prospecting video", "which tactic's ads should we stop", "what tactics does the model know".

## How
1. `get_workspace_context` if not called this session: the champion model, its KPI (revenue, or a count such as leads) and its currency. Several champions: ask which model, naming each by its KPI.
2. `get_creative_performance` with that `model_id`. Leave `include_spend` at its default unless the member only asked which tactics the model measures. Leave `spend_period` at its default unless the member named a period of marginal returns (`3`, `6` or `9` months judge with less history).
3. Check where the numbers come from before reading any cell, in this order:
   - `has_tactics` false: the model has no tactic breakdown and the list is its channels. Say "this model breaks down by channel, not tactic" before anything else.
   - `matrix_status` anything but ok: the cells could not be judged. Give the member the `note` in plain words and stop there. Never read an empty matrix as no spend.
   - `source_table` names which source answered. Anything other than the resolved taxonomy is the ads mart: say so once.
4. Read the cells with references/reading-the-matrix.md: the verdict fields, a cell that needs data, a channel-level row, the header tiles.
5. If the member asks what a tactic or its channel DROVE, that is a modelled contribution, not creative spend: `get_mmm_report` with `sections` `contributions` on the same model, and keep the two apart in the answer.
6. Draft, then `check_figures` with the draft before you show any figure you did not copy verbatim.

## Output
1. **The summary card** (see How to draw): one line on the basis (the model, the snapshot date, the months of marginal returns used, and whether the rows are tactics or channels), the header tiles the result carries (the pairs counted as synergy, drag or cannibal, the budget the tab marks saveable), each as returned or as unknown with its reason, and the action the matrix supports.
2. Chart: a matrix of tactics (rows) by asset type (columns), each cell coloured by the model's verdict (scale, refresh, move, stop; grey for needs data) and labelled with its spend as returned. Caption: the model, the snapshot, the currency.
3. A table of every cell: tactic, asset type, spend, attributed outcome, marginal return, state and action as returned, grouped by action, scale first. A cell that needs data shows its reason in place of a verdict.
4. One sentence per action group on what the model says to do, quoting the cells it rests on.

## Refuse
- A verdict on a cell that needs data, or on any cell when the matrix could not be judged.
- Calling channels tactics when `has_tactics` is false, or a channel-level row a tactic.
- Answering what a tactic drove from its spend or attributed revenue: that is the model's contribution.
- Treating an unknown saveable figure as zero, or adding cells into a workspace total the tiles do not carry.

## Go deeper
- references/reading-the-matrix.md: every verdict field, why a cell needs data, channel-level rows, the tiles and their null reasons, the period of marginal returns. Read before writing the table.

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
