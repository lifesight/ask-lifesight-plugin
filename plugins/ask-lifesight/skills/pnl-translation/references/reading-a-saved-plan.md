# Reading a saved plan
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

What `get_saved_plans` returns for one `plan_id`, and how to turn it into a finance view without adding a figure.

## Which plan

- The list marks the promoted scenario: that is the plan the team plans against. A saved plan is not the default
  unless it is promoted.
- Work still in progress is not listed; Ask Lifesight's own scratch solves are never listed either.
- If `get_saved_plans` returns zero plans, say so plainly and explain that a plan appears here
  once it has been saved with `save_budget_plan`. Don't offer to "look somewhere else".
- Several plans match the member's words: list them with their status and when saved, and ask.

## Scenarios

A plan returns one entry per scenario, the headline first: the scenario the plan runs on (the promoted one, else the
plan's active one), then the other solved ones, the unsolved last. Name the scenario and its plan window before any
figure.

Each scenario has a state:
- READY: the result is current for the model it was solved on.
- STALE: it was computed against an older version of the model. Say so in the first line; never present a stale
  result as fresh. A finance reader must know the forecast rests on a model that has since moved.

Each section (the allocation, the forecast, the weekly pacing) has its own status: ok, unavailable (the plan carries
none, and the result says why) or not applicable (a draft: nothing was solved). For a section that is not ok, say
why; never read it as zero.

## Figures and naming

- Spend and outcome cover the scenario's plan window, in the model's currency. Quote the window with them.
- The KPI by its label, never assumed to be revenue. On a count model the outcome carries no currency, and the
  efficiency is CPA (an amount per unit, lower is better), never ROAS.
- ROAS is a multiplier: "returns X for each unit of spend", never a percent margin.
- Channels by the console's label.
- A channel's `marginal_roi`, `saturation_level` and `headroom` are null where there is no
  curve to read them from (`curve_note` says why), and other values may be null where the
  platform had no figure. Report that as unavailable — never substitute a computed or
  estimated number.

A saved plan carries its own allocation, so compare it with today's spend by reading it:
each channel row has `current_spend` beside `optimised_spend`, and the summary carries the
platform's own deltas and ROAS. Never re-solve a saved plan to compare it. If the member does
want it re-run, `constraints.channels` holds the bounds it was solved with, ready to pass as
`channel_overrides` with `constraint_type="Custom"`.
A re-run is `start_budget_optimisation`, and only when the member asks for one.

## Pacing

The weekly pacing is drawn from the plan's own figures, one row per week, one column per channel. Quote a week or a
channel when a point needs it, and say what the grid shows: which channel carries the plan, where spend steps down,
what that means for the month ahead. On a long plan the per-channel cells may be offloaded to a table, with each
channel's total over the plan beside it.

## What a finance reader must not be told

- A forecast is the model's projection over the window, not a commitment.
- Promotion sets the scenario the team plans against; it moves no money and changes no ad-platform spend.
- Margin, payback, profit and annualised figures are not returned: say what would be needed (the member's own
  margin data) rather than estimating.
