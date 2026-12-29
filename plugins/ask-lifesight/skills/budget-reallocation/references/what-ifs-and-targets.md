# What-ifs and targets
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

Two variations on one solve. Both run through `start_budget_optimisation`; neither is arithmetic of yours.

## A what-if on one channel

A what-if is an ordinary optimise with **one channel pinned**. Get it wrong and the member is
shown a different plan from the one they asked about, with no way to tell.

1. Pin the channel as a multiple of its current spend, both bounds at the same value: `constraint_type` `Custom`
   and `channel_overrides` with one entry for that `channel`, `min_multiplier` and `max_multiplier` both at the
   multiple (20% more is 1.2, 30% less is 0.7, double is 2). The tool applies it to today's spend; you never read
   that spend and compute a bound from it.
2. A what-if stated as an amount ("hold Google at X") is the member's own figure: pass it as `min_spend` and
   `max_spend`, both equal to the amount as said.
3. Leave everything else alone. Channels the member did not name keep the strategy already
   chosen this session, so the what-if answers the question asked instead of re-planning the
   whole portfolio.
4. Say what was held and what moved: "Google pinned at +20% of current spend; every other
   channel still bounded by Current", quoting the pinned spend from the plan's own table. If
   the optimiser could not honour the pin, say so rather than reporting the plan it produced
   instead.
5. Leave `total_budget` blank unless the member also changed the total: the what-if moves one channel inside
   today's budget.

A floor with no ceiling is not a twenty percent increase: the optimiser may take the channel as far as the
strategy allows, and it will.

## The smallest budget that reaches a target

"What budget do I need to hit X revenue" or "to reach X leads" works backwards from the outcome.

1. `start_budget_optimisation` with `mode` `target_kpi` and `target_kpi_value` exactly as the member stated it,
   plus `constraint_type` and `time_period` as for any solve. Leave `total_budget` blank.
2. The platform's solver tries budgets until the optimised outcome reaches the target, within the bounds the
   constraints allow. The answer is `required_budget`.
3. Read the summary and the warnings before anything else. Today's spend may already reach the target; or the
   target may be out of reach within the constraints, in which case the result is the closest plan found. Never
   present a plan as reaching the target when the result does not say it does.
4. Present the required budget, the allocation that reaches it, and the result's own note on how the search
   ended.

- The required budget is a **solved plan's budget**, never the raw target figure and never
  arithmetic on revenue figures.

## After either

The result is a scratch solve, not a saved plan. Offer to save it (references/saving-and-promotion.md) or to set
it beside other budgets (the scenario-planning playbook).
