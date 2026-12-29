# Constraint types
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

The bounds the optimiser may apply to each channel's spend. Every bound is relative to what the channel spends
today on the model, which is why `get_current_budget_allocation` comes first.

## The five types

| Type | What it does | When to suggest it |
| --- | --- | --- |
| Current | Holds each channel close to today's spend | "keep my split, just refine it", or forecasting the status quo |
| Conservative | Small moves from today's split | low appetite for risk, stable channels the team knows well |
| Moderate | Balanced reallocation; the default when none is stated | the member has no preference |
| Aggressive | Large moves toward the model's optimum | the member wants the most return and accepts big shifts |
| Custom | Moderate everywhere, plus the bounds the member named on specific channels | the member names floors or ceilings on channels |

Describe the presets in words.
The exact numeric bands are resolved server-side by the platform's optimise endpoint; do not
compute or assert specific band percentages to the member beyond the qualitative guidance above.

## Rules that always hold

- **Zero-spend lock.** A channel currently at 0 spend stays at 0. The optimiser never
  "discovers" a brand-new channel on its own, and Custom cannot reopen one either: bounds are
  multipliers of current spend, and no multiple of 0 is greater than 0. Say so plainly if the
  member asks — do not promise a channel can be revived by constraining it.
- **Bounds are a band, not a target.** The returned per-channel spend is the optimiser's
  choice *within* the band — present the actual returned numbers, never the band edges.
- **Unplaceable budgets.** Bands are anchored to today's spend. A budget below what the channel floors add up to,
  or above what their ceilings allow, cannot be placed: the result says which spend it placed instead. Warn the
  member before solving when the budget is far from today's total.

## Custom

Ask `get_current_budget_allocation` first: the member cannot choose bounds without seeing their channels
and what each spends today. Then pass `channel_overrides` alongside
`constraint_type="Custom"` — one entry per channel the member named; everything else keeps
whichever strategy the member already chose this session (Moderate if they haven't chosen
one).

The call is `start_budget_optimisation` with `constraint_type` `Custom` and `channel_overrides`, one entry per
channel, each naming its `channel`.

Give **either** `min_spend`/`max_spend` (converted against the channel's current spend) **or**
`min_multiplier`/`max_multiplier` — never both for the same channel. A floor with no ceiling
leaves that channel open to the widest bound the optimiser allows. Never invent these values:
they must be what the member actually said.

A multiplier is a multiple of today's spend: 1.2 is twenty percent more, 0.7 is thirty percent less, 2 is double.

**Give both bounds unless the member truly named one.** A side left out falls back to the strategy's own bound, so
a floor alone on a channel can still be capped close to today's spend, which is rarely what "increase Google" meant.

Name channels as they appear in the result — the channel or its tactic both resolve. An
unrecognised name is refused with the list of the model's real channels; relay that list
rather than guessing which one they meant.

`Custom` with no overrides does NOT run: the tool returns `needs_input` asking which channels
to constrain. Never substitute a preset — the member chose Custom for a reason.

## Re-running

"Re-run with different constraints", a different budget or a different horizon means the earlier value no longer
applies: ask which one changes before calling. Never re-run the same request and show the same plan as if new.
