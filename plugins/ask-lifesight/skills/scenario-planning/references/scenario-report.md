# The scenario report
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

How to read and present `compare_budget_scenarios`. Ask for `response_format` `detailed` when the member wants every
channel per scenario or a chart.

## What the comparison carries

- Per scenario: its label, the total budget it resolved to, the optimised outcome in the model's KPI, the
  efficiency (ROAS on a revenue model, CPA on a count model) and the platform's own deltas against today's spend.
- Per scenario and channel: the optimised spend and its delta against today.
- The baseline every scenario was solved against, and any default the solve took (`defaults_taken`): disclose them.

Every delta is already computed against the shared baseline. Read them; never subtract one scenario's figure from
another's yourself. If the member asks for a difference between two scenarios that the result does not carry, say
it is not returned.

## What the scenarios share

All scenarios run on one model, one horizon and one baseline. Say so once under the table: it is what makes the
columns comparable. A budget expression ("current +20%") resolves against that baseline, never against a figure
read from another scenario.

## Naming

- The KPI by its label, never assumed to be revenue; a count carries no currency.
- ROAS on a revenue model, CPA on a count model (lower is better). Never both; leave the unused one out.
- Channels by the console's label, never the model's identifier.

## Constraint types in a comparison

- Same `constraint_type` across scenarios: the comparison is about the budget.
- Same `total_budget`, different `constraint_type` (Conservative against Aggressive): the comparison is about how
  far the plan may move from today's split. Say which one the member is comparing.
- **Zero-spend lock.** A channel currently at 0 spend stays at 0. The optimiser never
  "discovers" a brand-new channel on its own, and Custom cannot reopen one either: bounds are
  multipliers of current spend, and no multiple of 0 is greater than 0. Say so plainly if the
  member asks — do not promise a channel can be revived by constraining it.
- Each scenario's budget must be placeable within its bands: a budget far below or above today's total may come
  back with a note that it could not be placed. Relay the note in that scenario's column.

## Explaining the differences

- Where extra budget goes: the channels whose spend rises most between scenarios.
- Why the outcome rises less than the spend: the extra lands on channels further along their response curves.
  Draw one curve for the channel that swings most (`get_channel_saturation_curves`), operating point and
  inflection point marked.
- Never name a winner on the outcome alone: the efficiency column is the trade-off.
