---
name: saturation-and-headroom
description: Use for channel response curves, scaling limits and the return on the next advertising dollar. For count outcomes, report marginal cost per outcome. Route a complete budget split to budget-reallocation.
---
# Saturation and headroom

## Report the reliability of the curve

Read the exact `curve_period` dates. Include `scale_note` when supplied and identify missing markers. If the result omits scale verification, explicitly say the returned figures do not establish the scale. Report unavailable weekly spend separately. Never treat missing scale metadata as proof that the scale is wrong. For both prose and chart labels, copy the full-period spend from `operating_point.spend` and `optimized_point.spend`. Use `curve_points` only to draw the sampled line. Even at the same `spend_pct`, a sample can differ from a named marker. The marker wins. If a marker is missing, label it unavailable and never substitute a sample. Format INR spend and marginal CPA with exactly two decimals. Keep full-period spend separate from modeled outcome units and from the quarterly optimizer.

## Explain spend headroom relative to current spend

Copy `headroom_spend` and `headroom_pct` exactly as returned. Label the signed percentage “Change from current spend to the modeled optimum” in tables and charts. Current spend is the denominator. Never recompute the percentage or reverse the comparison.

- Negative headroom means current spend exceeds the modeled optimum. Say “The modeled optimum is about X% below current spend” using the magnitude of the returned percentage. Never say “current spend is X% above the optimum” because that uses a different denominator.
- For positive headroom, describe the optimum as above current spend. For zero spend headroom, say the two spend levels match. If the percentage is unavailable, omit the percentage comparison.

## When to use
"How far can I scale Google", "is Meta saturated", "where do returns fall off".

## How
1. `get_workspace_context` for the champion model, KPI, currency and exact channel names. For a cross-channel overview, start with `get_current_budget_allocation` or `get_mmm_report` with `sections` `marginal_roas`. State the period of that overview.
2. `get_channel_saturation_curves` for the channel on that model with `response_format` `detailed` (concise carries no curve points); pass `target_roas` only if the member named one. Use one call per channel requested or selected from the overview. The curve reports spend over its own period in the model currency and modeled outcome in the KPI's units. For an unavailable cap relay the actual note. A return target does not apply to a count KPI.
3. Use the cross-channel report if the member asks how that channel compares. Keep the report's period and the curve's period explicit.

## Output
When the detailed result contains points, use Python to render the actual response curve inline by default. Plot spend against modeled outcome using only `curve_points` in returned order, with the operating point, the model's optimised point, the inflection point and the saturation cap marked where the result carries them, each labelled with its value as returned. Shade from today's spend to the optimum as headroom when today's spend is below it, the stretch past the inflection (diminishing returns, not saturation) and anything past `sampled_to` (outside the data). Several channels: one panel each. Label the axes with the full-period spend currency and KPI unit. Caption the chart with the model and exact dates. Follow it with a compact Markdown table of the named markers, marginal efficiency and signed spend headroom. If the result carries no points, say so and show the marked points as a table.
Then report the channel's current spend, marginal return at that point (a ROAS multiplier on a revenue KPI; on a count KPI such as leads, a cost per outcome, lower is better), spend headroom and saturation level as returned. Label spend headroom in the model currency for the full curve period. Label any supported additional modeled outcome separately in the KPI's units. If the result does not supply an outcome headroom figure, describe only the returned curve points. Include a cross-channel comparison when requested and supported.

## Refuse
Reading a point off the curve yourself (drawing the returned points is fine; labelling a spot between them with a figure is not): what a channel would get under a budget comes from `start_budget_optimisation`, not from the curve. Never turn headroom into a recommended spend figure the result did not carry.

## Rules that hold for every step

- Start with `get_workspace_context` if you have not this session: it names the workspaces, the champion model, its KPI, currency and data window, the promoted plan, today's date.
- Quote figures exactly as the tool results give them, with their unit and currency. The server computes totals, shares and deltas where they are given; quote those rather than computing your own.
- A `needs_input` warning is a question to put to the member with the options it lists, never a value to guess. A `no_data` warning is a fact to state, never a reason to call again with the same arguments.
- Before answering, compare every marker label to its named field, verify that every headroom percentage uses current spend as its base, then call `check_figures` on the formatted draft. Use its `redacted_draft` if any figure is unverified.
- Every result carries `provenance`: which platform read each figure came from. Name the model and the window once, so the member knows what the figures rest on.
