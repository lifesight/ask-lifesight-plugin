# Reading a channel's response curve
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

How to read what `get_channel_saturation_curves` returns with `response_format` `detailed`, field by field.
Answer from the fields, never from eyeballing the points.

## The window
- Spend on the curve covers the whole curve period (the model's own window for the curve), not a week and not
  a month. Say the period once, in the caption and in the prose.
- The per-week headroom figure is the only weekly figure the result computes for you. Never divide a period
  figure by a number of weeks yourself.

## The four marked points
| Point | What it is | How to say it |
|---|---|---|
| `operating_point` | today's spend at the end of the curve period, with its marginal return | "at today's spend the next unit returns ..." |
| `optimized_point` | the model's own optimised spend for the channel, with its marginal return | "the model's optimum sits at ..." |
| `inflection_point` | where the next unit returns the most | "past this, each extra unit returns less than the one before" |
| the saturation cap | where the next unit stops earning the target return | "the next unit stops earning the target at ..." |

- **Past the inflection?** `past_inflection` compares today's spend (`operating_point`) with the
  `inflection_point`, where the next unit returns the most. Past it, each further unit returns
  less than the one before: diminishing returns, not saturation, and never a reason on its own
  to cut spend. It is null when today's spend is at the inflection (on a grid-placed point, inside
  `from_pct` to `to_pct`), and `inflection_point` is null when the curve has none: relay
  `inflection_note` either way, never invent a point.

## The cap and the target
- With no `target_roas` argument the cap is read against the platform's default target. Say which target the
  cap is against, as the result gives it.
- A null cap with a note means the return stays above the target to the last spend on the curve. Relay the
  note and the spend the curve was sampled up to, if the result carries it. Never extend the curve to find one.
- A cap that could not be computed is `unavailable`, with the platform's reason. That is not "no cap" and is
  never evidence of headroom.

## Revenue and count models
- On a revenue or profit model the marginal return is marginal ROAS: a multiplier.
- On a count model (leads, sign-ups, installs) it is marginal CPA: the spend per extra outcome, lower is better.
  There is no ROAS on a count model and no return target, so the cap's note says so.
- Never quote a ROAS for a count model or a CPA for a revenue one.

## The Hill ceiling
- **Per week and against the ceiling.** When `points_source` is `hill` the curve is the model's
  own Hill function: `hill.ceiling` is the most the channel can return over the window,
  `share_of_ceiling` on each point how much of it that spend reaches, and every point's
  `weekly_spend` is its spend per week. Quote those fields as they are ("₹X a week, at N% of the
  ceiling"), never divide or multiply a figure yourself.
- The ceiling is reached by no finite spend. Headroom against it is room on the curve, never a forecast.

## Headroom
- `headroom_spend` is the optimised point's spend less today's, over the curve period; the per-week and percent
  figures beside it are the same distance in other units. `headroom_note` gives the definition: relay it when a
  member asks what headroom means.
- Negative headroom means today's spend is past the model's optimum.
- Each headroom figure is null when a spend it needs is missing: say unavailable.

## The end of the data
- `sampled_to` is the last spend the platform sampled. Past it the platform repeats the last response. Shade it
  as outside the data and never describe the flat run as a ceiling or saturation.

## What the curve cannot answer
| The member asks | Answer with |
|---|---|
| What the channel would earn at a budget | `start_budget_optimisation` (a solve) |
| Every channel's headroom at once | `get_current_budget_allocation` (one read) |
| What the channel drove last quarter | `get_mmm_report` with `sections` `contributions` or `incremental_revenue` |
| How sure the curve is | the curve is a point estimate with no band; a lift test anchors it |
| Whether the model trusts this channel | `get_mmm_report` with `sections` `attribute_quality` (model-health-check) |

## The index-shaped curves
The `response_curves` section of `get_mmm_report` is an index shape (a fraction of a ceiling), never money.
Never quote a spend or an outcome from it; use this tool for the channel's curve in money.
