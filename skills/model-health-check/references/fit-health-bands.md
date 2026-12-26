# Fit-health bands

The Models page judges a model's fit with three bands. They are the product's rule, not a figure to compute
and not an industry norm. Use them, and only them, to grade the fit figures `get_mmm_report` returns in
its `accuracy` section, which the server already grades in `fit_health`. The `backtests` section's holdout
accuracy has no band: report it as returned.

| Metric | Pass | Warn | Outside both bands |
|---|---|---|---|
| MAPE (fit error, percent) | at or under five percent | at or under ten percent | above ten percent |
| NRMSE (normalised error) | at or under 0.10 | at or under 0.18 | above 0.18 |
| Accuracy (the platform's R-squared, percent) | ninety or above | eighty or above | below eighty |

Lower is better for MAPE and NRMSE; higher is better for accuracy.

## Wording a verdict
- All three pass: "fit for planning".
- Any warn, none outside both bands: "use with care", naming the metric that warned.
- Any metric outside both bands: "not yet fit for planning", naming the metric.
- A metric the report did not carry gets no grade: say it was not returned. A verdict built on two metrics says
  so.
- Quote each figure exactly as returned with its unit, then its band. Never round a figure across a band edge.

## What the bands do not cover
- Calibration, attribute quality and collinearity have no bands. Report them as findings ("three channels are
  anchored by a lift test", "the model flags two channels"), never as pass or fail.
- A good fit does not make a channel's return measured. A channel without a lift-test anchor is fitted,
  whatever the accuracy.
- The bands judge the model as a whole. A model can pass and still be unreliable on one channel that moves with
  another (`input_correlation`).

## Comparing a challenger with the champion
- Read both with the same sections, on their own data windows.
- Compare band against band, not decimal against decimal: two models in the same band are equally fit by the
  product's rule.
- Say which one is better on the holdout, and that promotion is decided on the Models page by a person.
