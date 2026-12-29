---
name: pnl-translation
description: "Explain the financial impact of a saved marketing budget plan using forecast outcomes, projected ad spend, phasing and available returns. Use for a CFO briefing, P&L review or “How much have we planned to spend each month?” Keep forecast revenue distinct from profit. For a new allocation use budget-reallocation."
---
# P&L translation

The plan the team works against, read as it was saved, in words a finance reader can act on.

## When to use
"Put the plan in finance terms", "what does this mean for the P&L", "the CFO wants the numbers", "how does spend phase over the quarter".

## How
1. `get_workspace_context` if not called this session: the promoted plan, the model's KPI and currency.
2. `get_saved_plans` with no arguments: the saved plans, the promoted scenario marked. The member named a different plan: find it in the list; several match: ask.
3. `get_saved_plans` with that `plan_id` and `response_format` `detailed`: one entry per scenario, the promoted one first, each with its state, plan window, optimised allocation with the platform's totals and deltas, the monthly forecast and the weekly pacing schedule.
4. `get_current_budget_allocation` with the plan's `model_id` only if the member wants today's split beside the plan; a saved plan already carries current against optimised spend per channel, so never re-solve it to compare.
5. Draft, then `check_figures` with the draft before you show it.

## Output
1. KPI tiles on top: total planned spend, forecast outcome, efficiency (ROAS, or CPA on a count model), each with its unit and the plan window.
2. Chart: current against planned spend per channel as paired bars; the monthly forecast as a line with its band where the plan carries one.
3. A finance table: total spend, forecast outcome and efficiency, current against plan, and the delta the result gives. State the plan window and the currency once.
4. Three sentences a finance reader can act on: where the money goes, what it is forecast to return, what is assumed (the model, the window, the plan's state).
5. When asked how spend phases: the weekly pacing from the plan, quoted for the weeks that matter, never retyped in full.

## Refuse
- Converting currencies, annualising, or computing a margin, payback or profit the platform did not return.
- Presenting a forecast as a commitment or a guarantee.
- Presenting a stale scenario as current, or a section the plan does not carry as zero.
- Re-solving a saved plan to read it.

## Go deeper
- references/reading-a-saved-plan.md: scenarios, READY against STALE, section statuses, pacing, KPI naming for a finance reader. Read before writing the table.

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
