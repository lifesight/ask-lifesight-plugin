# Reading the results and the design sections
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

What `get_geo_experiments` returns in its `results` section and the design sections, and how to say it.

## The result rows
- The result rows are one row per cell: the primary (outcome) KPI of the latest measurement. Each carries
  `lift_pct` (a percent), the p-value and `significant`, and says its phase, KPI and measurement. The first
  cell is marked primary: that marks the cell, not the KPI. Report the primary KPI first.
- `secondary_results` holds each secondary KPI's rows; each names its KPI by a code the record maps to a name.
- A secondary KPI's row always names the first cell, whichever markets it measured (the
  platform does not say whether it is that cell's or the whole experiment's): never report it
  as a cell's or a channel's result.
- `significant` is the platform's flag at p < 0.05, whatever the experiment's alpha; quote
  the p-value with it.
- Lead with the lift percent. The point estimate is the average effect on a primary row and the absolute lift
  on a secondary one. What the interval bounds is not confirmed, and a primary row's interval does not always
  contain its estimate: never describe it as a confidence range of the lift, never quote a confidence level, and
  draw it as returned.
- Once a post-treatment measurement exists, `results` are its rows and `treatment_results` the
  treatment measurement's (empty until then). They answer different questions (the lift while
  treated, and what remained after): report both, never merge them into a single "the lift
  was X". When `treatment_measurement` is "unavailable" the treatment rows could not be read
  this time: say so, never that the experiment has none.
- Every other section is an object whose `status` is "ok", "unavailable" (it could not be
  produced; `error_message` says why) or "not_applicable" (it does not apply to this
  experiment: live progress of a finished one, the secondary fit of one with no secondary KPI).

## lift_over_time
The series behind the lift: the treatment markets against their counterfactual. You see only how many points
each cell has, never the points, and not the chart. Point the member to the chart; never describe its shape,
read an effect into it, or state a treatment or control total. Its dates are the platform's own and are still
being confirmed against the treatment calendar: say its markers may not line up with the experiment's dates.

## The design sections
- `power_curve` is about the design, not the result: for each cell a design (`selected` true
  when the experiment chose it; otherwise the best-ranked recommendation, which was not run) and
  how many points its curve has; `missing` names a cell with no curve. You do not
  see the points or the chart: point the member to it. The platform's curve mixes every test
  duration the design was simulated for, so the same effect size can show different power; never
  read a single minimum detectable effect off it.
- **Not significant is a result.** Report it as one, with the p-value, rather than
  presenting the point estimate as if it were established.
- `pre_period_fit` shows how closely the synthetic control tracked the treatment markets, for
  the same design as `power_curve`. Its last points (marked "Simulated test" on the chart) are
  the design's simulated test, where the treatment line includes the simulated effect: never
  read them as the markets' real behaviour. You see the design and a count, not the points or
  the chart: point to it. The platform sends no fit error (MAPE) for the primary KPI; the
  product computes one from this series. Never state or estimate one.
- `secondary_fit` (ask for it) is the same question for each secondary KPI, from the platform's
  own fit read: per cell and KPI code (named by `experiment.secondary_kpis`), the fit for
  `measurement_id` (the latest measurement, or `market_selection`, the design, when nothing is
  measured), with the platform's fit error `mape` and, for a measurement, the design's
  `design_mape`, both in percent. Quote them as the platform's; a lower MAPE is a closer fit.
  You see a count of points, not the points or the chart: point to it, and say its dates are the
  platform's and not yet confirmed against the experiment's calendar. `missing` names a cell
  without a fit, `fit_error_missing` a fit error that could not be read.
- A result that is not significant is never proof of no effect: say the test could not tell the effect from
  zero.

## recommendations
- Power, minimum detectable lift and the estimated-lift figure are fractions. The estimated-lift figure is not a
  lift estimate: it is what the design reads when the true effect is zero, a measure of bias. Additional spend
  and estimated cost are the same figure.
- The recommendations are the platform's top ten designs across all cells, not every design:
  a cell, or the selected design, can be missing from them.
- Market recommendations only exist for an experiment that went through market selection.
  Their absence is normal and does not invalidate the lift numbers.

## control_markets
- For each cell's design: the test markets and the control markets, each control mapped to a weight, a
  fraction.
- The control is a weighted blend of these markets, not untreated markets run side by side. Say so.
- The listed weights add up to less than one. Never rescale them or call the rest other markets.
- A cell whose weights could not be read is named with the reason.

## What a test does not establish
- The lift at spend levels the test did not run.
- The channel's return outside the test markets and window.
- A cause for a non-significant result.
