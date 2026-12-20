# Saving and promotion

Three different acts. Name each one correctly: members act on what they are told happened.

| Act | Tool | Scope | What it changes |
| --- | --- | --- | --- |
| A solve | `start_budget_optimisation` | read | nothing the team sees: a scratch scenario in this connection's thread |
| Saving | `save_budget_plan` | `lifesight.write` | a named plan, visible to colleagues in the console |
| Promotion | `request_plan_promotion` | `lifesight.decide` | after the member approves in Lifesight: the scenario the team plans against |

No money moves in any of them: no payment runs and no ad-platform spend changes.

## Member-facing replies

Use names in the reply and IDs only in tool arguments. Omit identifiers from every table, link label and follow-up. Keep the exact returned review URL behind a “Review in Lifesight” link. Never display a bare URL. Confirm the named save separately from the pending proposal. Show the proposal terms, channel split, expiry, decision and execution state when available.

For a status check, use the original request in this conversation, even when another plan has the same name. Read the current default separately with `get_workspace_context`. Show the proposal name, decision, execution and current default name. If execution and the current default disagree, report both. Do not repeat a write.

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
3. It returns an `approval_id` (or a handle while the solve runs) and when the request expires. Tell the member it
   is waiting for their approval in Lifesight, with the link the result carries.
   Quote the fresh proposal's channel amounts and requested budget in the returned currency.
   Keep the saved plan separate, even when both requests used identical inputs.
4. Asked whether it went through: `get_approval_status` with that `approval_id`. The decision and the execution are
   separate: an approved proposal can still be executing, or its outcome unknown. Only `execution_status`
   `applied` confirms the promotion. Never say a plan was promoted on any other status.
5. Without decision access the tool refuses with a sentence naming where the member enables it: relay it.
