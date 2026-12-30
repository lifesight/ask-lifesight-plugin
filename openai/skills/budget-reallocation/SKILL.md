---
name: budget-reallocation
description: Use for marketing allocation, optimization, saving and promoting plans, checking approval or execution status and verifying the current default, and for declining direct ad-platform budget changes or plan deletion before any lookup.
---
# Budget reallocation

## Check the request before any tool

- A request to move money or change budgets directly in an ad platform is outside Lifesight planning. Explain that Lifesight can model a reallocation. Stop without calling any tool, reading workspace context, searching for other plugins or suggesting a connection.
- For deletion or archival, direct the member to Plan → Plan List in Lifesight to manage saved plans. Stop without any tool call, even to find the plan. Do not list plan IDs.
- If the member names a workspace, compare it only with their authorized memberships. Use existing context or one unscoped `get_workspace_context` when needed. For an unavailable workspace explain the access limit and stop. Do not query it, switch, confirm its existence or mention any membership names, counts, IDs or the active workspace. The entire refusal can be “I can’t access the requested workspace with this connection.”
- Apply the context and calculation steps below only to supported requests.

## Existing proposal or default status

For a status follow-up, skip the solve, save and promotion steps. Use the original approval ID from this conversation privately with `get_approval_status`. Never select by plan name alone. If the request is ambiguous, ask which proposal to check. Read fresh `get_workspace_context` for the same workspace to verify the current default. Use identifiers internally to distinguish same-named plans. Only `applied` confirms execution. Report any mismatch or unavailable verification explicitly.

Show only the proposal name, decision, execution status and verified current default by name in a compact table. Never print approval IDs, plan IDs, scenario IDs, handles, UUIDs or raw URLs in the reply, including tables and follow-ups. Check the final answer for identifier rows and remove them. Keep any required review link as labeled Markdown.

For status alone, stop here. If the member also asks to verify figures, use fresh `get_saved_plans` details for the exact promoted scenario and separate save. Compare them with the original proposal. After those reads, format modeled Leads for both the promoted scenario and separate save to exactly two decimal places without currency. Include those displayed counts in the same `check_figures` draft as the formatted amounts before quoting them. Use `redacted_draft` for unverified amounts and omit unchecked amounts if verification fails. Never use a figure match as proof of execution.

## When to use
"How should I split X across channels", "reallocate my budget to maximise return", "what if I cut 10%".

## Forecasting

For a forecast of a new allocation, use the ordinary what-if path below. Request `sections`
`allocation` and `forecast` together on the same solve, without passing calendar dates. If the forecast
is unavailable, explain the gap without starting a second solve. Attribute the forecast to the
split returned by the optimizer, with its model, dates, KPI and constraints. Never present that outcome
as a forecast of a different fixed channel mix. For a saved plan, use the pnl-translation workflow
with `get_saved_plans` and its detailed scenario projections. Never re-solve a saved plan for a forecast. A forecast request alone never asks for a save or promotion.
For multiple budgets against a common baseline use scenario-planning.

## New named save or default proposal

Use this path for a new save, promotion or both, even with an exact budget. Skip the ordinary what-if steps. For an existing request use the read-only status path above.

1. Before either write, call `get_workspace_context` then `get_current_budget_allocation` for the selected model in that workspace. Read the monthly baseline once for context only, even for a fixed quarterly amount. Confirm the model and currency. If the read fails, the baseline is unavailable or the model or currency conflicts, stop before writing and explain the gap. Keep the requested total, horizon and constraints. Never substitute or extrapolate the baseline.
2. Only if asked to save, use `save_budget_plan` once. Poll `get_budget_optimisation` only for a pending save handle. Stop if the save is unconfirmed. For a save alone, skip to step 6.
3. Only if asked to change the default, use `request_plan_promotion` once for a separate proposal. When both actions are requested, the named save must finish first. For a preparing handle check `get_approval_status` with that handle. Do not announce a pending approval while still preparing.
4. For a pending decision, read `data.expires_at` and `data.url` from this proposal. If either is missing or unusable, make one read-only `get_approval_status` lookup with the original approval ID or handle when available. Keep valid fields and use the latest decision and execution state. If no longer pending, report that state without asking for approval. Never repeat a write to recover missing details.
5. In the first pending reply include a **Review by** row with the expiry date, time and UTC offset from `data.expires_at` (Z means UTC). If still unavailable, show **Expiry unavailable** in that row. Never infer a deadline from plan dates or a default lifetime. Link **Review in Lifesight** to the exact returned URL in Markdown. If the link is missing, direct the member to the conversation in Cockpit. Keep the link separate from the numeric draft.
6. **Check the figures before the first pending reply.** After the fresh proposal and any status lookup, always call `check_figures` in the same workspace and thread, even for verbatim amounts in a table without a chart. Pass the complete formatted allocation as `draft`, including currency, requested budget, plan dates, each channel amount, total and any modeled outcomes. For a save alone, check the saved figures if quoting any. Keep internal IDs, URLs and private instructions out of the draft.
7. Wait for the result before showing amounts. If figures are unverified, use the returned `redacted_draft` without restoring hidden values. If the check fails or a needed redaction is missing, omit unchecked amounts and explain why. Preserve confirmed statuses, the pending Review by row and review link or fallback. Never repeat a solve or write to verify figures.

## How
1. Use `get_workspace_context` and `get_current_budget_allocation` for the same model. This one-month baseline anchors the constraint bands. Use the matching model ID to confirm any missing currency or KPI. If units are unavailable or conflict, flag the gap. Never scale the monthly amount into a quarter. Compare current and optimised amounts from the same solve and period.
2. `start_budget_optimisation` with `mode` `maximise`. For “same spend”, “unchanged budget” or “reallocate current spend” without a stated amount, pass `total_budget` as `"current"`. This resolves the model's own baseline for the requested horizon to currency precision. Never substitute the one-month allocation. For an explicit amount or change, pass the member's exact figure or expression as text (e.g. `"500000"` or `"current -10%"`). Report the solver's returned period and total. Give both calendar dates from the returned plan window. Compare them to today. If the window has ended, lead with “Historical model scenario” and both dates, even if the question says next quarter. Explain that the model cannot forecast the upcoming quarter from this window. Never shift dates or relabel the result as future spend. If dates are missing, say they are unavailable and do not assign a calendar quarter. Distinguish modeled incremental leads from total leads. State the applied constraint and any defaults. A headroom of −50% means the optimum is 50% below current spend. Never reverse the denominator. `time_period` as stated (blank = a quarter, disclosed). `constraint_type` as stated (blank = Moderate, disclosed): Current keeps channels where they are, Conservative, Moderate and Aggressive widen the bands, Custom takes `channel_overrides` the member named. `sections` `allocation` and `forecast`. Never pass dates: the plan window is derived from the horizon and the model's own data.
3. If the result is a handle (`data.status` `running`), read `get_budget_optimisation` every `poll_after_s` seconds until `completed`. If the initial result is complete, use it directly. Never poll or start a second solve for a completed result.
4. `get_channel_saturation_curves` for the two channels the plan moves most: headroom and the marginal return explain the move (on a count KPI such as leads the marginal return is a cost per outcome, lower is better).

## What-ifs
"What if I increase Google by 20%" is an ordinary optimisation with one channel pinned: `constraint_type` `Custom` and `channel_overrides` with `min_spend` and `max_spend` both at the target figure. Take the channel's current spend from `get_current_budget_allocation` and pass the figure the member wants; never do the percentage yourself. A floor with no ceiling is not a pin.

## Output
For spend and pacing follow references/plan-report.md. Use the returned totals. Format every INR amount with exactly two decimal places, including CPA, marginal CPA, spend and deltas in both prose and tables. Read current and optimized CPA from `overall_current_cpa` and `overall_cpa` under `totals` or `allocation.summary`. Use the plan's reporting values, never a ratio calculated from rounded leads or a different current-budget period. Display modeled Leads with exactly two decimal places and no currency symbol in prose, tables and chart labels, including current, optimized and delta counts. Use the KPI label and unit even when the fields are named `total_current_revenue` and `total_optimised_revenue`. Keep ROAS as a multiplier.

Use `headroom_pct` relative to current spend. For negative headroom say “the optimum is X% below current spend.” Never say “current spend is X% above the optimum” using that percentage. Quote the model's exact plan window, including when it is historical. For a save or default change follow references/saving-and-promotion.md and use the fresh proposal's figures in the review reply.

For a completed what-if, show the total, plan dates, constraints, outcome and efficiency as a compact summary. Use Python to render an inline diverging horizontal bar chart of the returned spend deltas by channel around zero. Keep currency on the axis. If deltas are unavailable, use paired current and optimized bars from the same solve. Use constrained layout with channel names on the left axis, a short padded title and space for long names. For signed deltas use symmetric limits with at least 15% padding beyond the largest absolute delta. If all returned changes are zero, use the table alone. No bar-end labels or numeric annotations on the bars. Show exact signed amounts in the table only. Include a compact Markdown table with current spend, optimized spend and the returned delta. Explain the top moves in two sentences using the relevant curves. For a named save or promotion, skip the chart and show the plan status and any fresh proposal allocation as a table. The solve creates a temporary scenario and can retire earlier scratch scenarios from the same conversation. Describe the returned result as a what-if. On an explicit request to keep it, use `save_budget_plan` with the member's name, confirmed total in the model currency, horizon and constraints. It needs `lifesight.write` and leaves the workspace default unchanged. Poll its handle for confirmation if the save runs in the background.

When explicitly asked to change the workspace default, use `request_plan_promotion` with `lifesight.decide` and a confirmed total, horizon and supported constraints. If the user asks for Custom channel bounds, explain that promotion cannot use those bounds and ask how to proceed. The request creates a fresh proposal, whose allocation may differ from a named save. Show the fresh allocation, requested currency and amount, dates, constraints, decision and execution state. For a pending proposal always include the Review by row and review link or fallback above. Never invent a URL, repeat the write or approve on the member’s behalf. Name the saved plan and proposal separately. Never print approval IDs, plan IDs, scenario IDs, handles, UUIDs or raw URLs in the confirmation. Remove identifier rows before sending. Read `get_approval_status` and report a changed default only when `execution_status` is `applied`. State the reported outcome if the approval is pending, rejected or expired, or if execution remains in progress, did not run or is unknown.

## Refuse
Inventing a budget, a horizon or a constraint the member did not state; promising an outcome the forecast section did not carry; a budget far from today's spend without saying first that the bands may not place it.

## Rules that hold for every step

- Start with `get_workspace_context` if you have not this session: it names the workspaces, the champion model, its KPI, currency and data window, the promoted plan, today's date.
- Quote figures exactly as the tool results give them, with their unit and currency. The server computes totals, shares and deltas where they are given; quote those rather than computing your own.
- A `needs_input` warning is a question to put to the member with the options it lists, never a value to guess. A `no_data` warning is a fact to state, never a reason to call again with the same arguments.
- Preserve the returned channel deltas and totals, with two decimal places for INR. Never adjust a channel to balance a table. Keep each solve’s allocation separate. If a later save or proposal differs by even one minor unit, identify the difference and quote the fresh figures. Do not attribute it to rounding without evidence. If figures disagree, flag the discrepancy and omit the disputed change.
- For recommendations, saves, promotions and follow-ups with business figures, call `check_figures` on the final numeric draft before answering. Check after the last relevant result. Do not add numbers after checking or run a second check on the same draft. Keep unverified values redacted.
- Every result carries `provenance`: which platform read each figure came from. Name the model and the window once, so the member knows what the figures rest on.
