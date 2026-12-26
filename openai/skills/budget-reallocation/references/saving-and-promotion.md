# Saving and promotion

Three different acts. Name each one correctly: members act on what they are told happened.

| Act | Tool | Scope | What it changes |
| --- | --- | --- | --- |
| A solve | `start_budget_optimisation` | read | nothing the team sees: a scratch scenario in this connection's thread |
| Saving | `save_budget_plan` | `lifesight.write` | a named plan, visible to colleagues in the console |
| Promotion | `request_plan_promotion` | `lifesight.decide` | after the member approves in Lifesight: the scenario the team plans against |

No money moves in any of them: no payment runs and no ad-platform spend changes.

## Member-facing replies

After the fresh proposal and any status lookup, call `check_figures` before the first pending reply. Check the formatted budget, dates, channel split, total and any modeled outcomes together in the same workspace and thread. This applies even to copied values without a chart. For a save alone or a read-only follow-up, check any business figures after the relevant results. For saved and promoted scenarios, format modeled Leads as counts with exactly two decimal places and no currency symbol before `check_figures`. Quote only the checked display values. Keep the returned CPA independent of rounded counts. Use `redacted_draft` for unverified figures. If verification is unavailable, omit unchecked amounts and explain the gap. Keep the recorded decision, execution state, deadline and review instructions independent of the figure check. Never rerun a write or solve for verification.

Use names in the reply and IDs only in tool arguments. Omit identifiers from every table, link label and follow-up. Keep the exact returned review URL behind a “Review in Lifesight” link. Never display a bare URL. Confirm the named save separately from the pending proposal. Show the fresh proposal terms, channel split, decision and execution state. In the first pending table always include a **Review by** row using `data.expires_at` with the date, time and UTC offset. If the deadline or link is missing or unusable, check the original request once with `get_approval_status`. Keep valid fields and use the latest status. If still pending and the deadline is unavailable, show **Expiry unavailable** in that row. If the link is unavailable, direct the member to the conversation in Cockpit. Never guess a deadline or invite approval after expiry.

For a status check, use the original request in this conversation, even when another plan has the same name. Read the current default separately with `get_workspace_context`. Show the proposal name, decision, execution and current default name. If execution and the current default disagree, report both. Do not repeat a write.

## Before a new save or promotion

Call `get_workspace_context` then `get_current_budget_allocation` for the same workspace and model before either write, even for an explicit budget. Use this monthly baseline once for context only. Stop on a failed read or conflicting model or currency. Keep the member’s exact budget, horizon and constraints. For a combined request finish the named save before requesting the separate promotion. Skip this step for read-only status checks.

## Saving

1. Only when the member asks to save, keep, name or share a plan.
2. `save_budget_plan` with the `model_id`, the `plan_name` the member gave and the `total_budget`,
   `constraint_type`, `time_period` and `channel_overrides` of the plan they mean. It optimises those inputs again
   and saves the result.
3. A handle may come back: read `get_budget_optimisation` with the `handle` until it completes.
4. Saving does not make the plan the workspace default. Say so if the member seems to expect it.
5. Without write access the tool refuses with a sentence naming where the member enables it: relay it.

## Promotion

1. Only when the member asks to promote, apply or make a plan the default.
2. `request_plan_promotion` with the `model_id`, `plan_name`, `total_budget`, `constraint_type` and `time_period`.
   It runs a fresh optimisation, which can differ from a plan saved earlier, and raises a proposal for the member to
   approve or reject in Lifesight. It never promotes on its own.
3. For a preparing handle use `get_approval_status` with that handle. Only a pending decision needs a
   Review by row and review link. Keep the returned `approval_id` private for the status check.
   Quote the fresh proposal's channel amounts and requested budget in the returned currency.
   Keep the saved plan separate, even when both requests used identical inputs.
4. Asked whether it went through: `get_approval_status` with that `approval_id`. The decision and the execution are
   separate: an approved proposal can still be executing, or its outcome unknown. Only `execution_status`
   `applied` confirms the promotion. Never say a plan was promoted on any other status.
5. Without decision access the tool refuses with a sentence naming where the member enables it: relay it.
