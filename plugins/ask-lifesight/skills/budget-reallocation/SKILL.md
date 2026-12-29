---
name: budget-reallocation
description: "Optimize one marketing budget allocation across channels using marketing mix modeling (MMM) and modeled response curves. Use for “How should I split next quarter’s ad spend across Google Ads, Meta Ads and TikTok Ads?”, “What if I increase paid search spend by 20%?” or “What budget would reach my target?” For side-by-side forecasts use scenario-planning."
---
# Budget reallocation

Plan a budget forward from the model's response curves: one solve, explained, and kept only if the member asks.

## When to use
"How should I split X across channels", "reallocate to maximise return", "what if I cut 10%", "what if Google gets 20% more", "what budget do I need to reach my goal", "what revenue should we expect from next quarter's budget".

## How
1. `get_workspace_context` if not called this session: the champion model, its KPI (revenue or a count such as leads), its currency and data window. Several champions: ask which model, naming each by its KPI.
2. `get_current_budget_allocation` for that `model_id`: what each channel spends today. Every constraint band is a multiple of today's spend, so this split anchors everything after it. Quote it when the member has to choose bounds.
3. Settle the three inputs, and ask for all missing ones in ONE reply:
   - Budget: the figure exactly as the member said it, as text. A change on today's spend is an expression ("current -10%", "current +20%"); never work the figure out yourself. No figure named means reallocate today's spend: leave `total_budget` blank and say so.
   - Horizon: `time_period` as stated; blank takes a quarter, disclosed in the result.
   - Bounds: `constraint_type` as stated; blank takes Moderate, disclosed. Custom needs `channel_overrides` for the channels the member named (references/constraint-types.md).
4. `start_budget_optimisation` with `model_id`, `mode` `maximise`, the inputs above and `sections` `allocation` and `forecast` (add `pacing` or `worksheet` only when asked how to phase it: one solve serves every section). Never pass dates: the plan window is derived from the horizon and the model's own data end.
   - A target ("what do I need to hit X") is `mode` `target_kpi` with `target_kpi_value` as the member stated it (references/what-ifs-and-targets.md).
   - A what-if on one channel is `constraint_type` `Custom` with that channel pinned (references/what-ifs-and-targets.md).
   - The forecast belongs to the split the solve returns. If the member's media plan fixes its own channel amounts, say where the split differs from theirs.
5. A `needs_input` warning lists the questions still open: put them to the member with their options, run nothing until they answer.
6. A handle comes back when the solve runs long (`data.status` `running`): read `get_budget_optimisation` with that `handle` after `poll_after_s` seconds, until `completed`. One solve runs at a time on a connection; never start a second meanwhile.
7. `get_channel_saturation_curves` for the two channels the plan moves most, with `response_format` `detailed`: the curve explains why spend moves to one and away from the other.
8. Draft the report (references/plan-report.md), then `check_figures` with the draft before you show it.
9. Only if the member asks: `save_budget_plan` under the name they give (needs the `lifesight.write` scope), or the promotion path in references/saving-and-promotion.md.

## Output
1. **The summary card** (see How to draw): the outcome change in the model's KPI and the efficiency (ROAS on a revenue model, CPA on a count model) as tiles, as returned, the move that decides it, and the main caveat.
2. Chart: current against optimised spend per channel as paired horizontal bars, channels named as the console names them, sorted by the size of the move; or a diverging bar of the delta per channel (gains right, cuts left). Caption: the model, the horizon, the constraint type, the currency.
3. The full table: every channel with current spend, optimised spend, delta and delta percent, marginal ROI, and the optimiser's saturation level and headroom as returned (its own measure, not the curve's spend to the optimum); N/A where the result has no figure.
4. The why: two or three sentences per largest move, from the curves (a channel past its inflection point gives up spend to one still short of its optimum). Draw the two curves you read with `get_channel_saturation_curves` (detailed), with the operating point and the inflection point marked.
5. What was held and what moved, every default the result says it took, and the result's own budget note when the budget could not be placed.
6. The forecast as a headline tile, when the section was asked for.
7. Close with the next steps the member can take: save it, compare budgets (scenario-planning), see how to phase it.

## Refuse
- Inventing a budget, horizon, constraint or bound the member did not state.
- Computing a budget, a bound or a spend from a percentage yourself: expressions and multipliers exist for that.
- Promising an outcome the forecast section did not carry.
- Running a budget far from today's spend without first saying the bands may not place it.
- Calling a scratch result a saved plan, or a saved plan the workspace default.

## Go deeper
- references/constraint-types.md: what each constraint type does, the zero-spend lock, Custom bounds. Read when the member asks what a type means, chooses Custom, or names a bound.
- references/what-ifs-and-targets.md: pinning one channel, and the target mode with its outcomes. Read for any "what if" or "what budget do I need".
- references/plan-report.md: which figures the result carries, KPI and channel naming, the N/A rules. Read before writing the report.
- references/saving-and-promotion.md: saving, promoting through the member's approval, reading the decision. Read when the member asks to keep, share, apply or promote a plan.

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
