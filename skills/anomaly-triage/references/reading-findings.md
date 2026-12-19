# Reading the anomaly scan
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

What `detect_spend_anomalies` judges, how, and what its fields mean. Every value is the warehouse's
own; the detector compares each entity with its own recent history.

## Contents
- The window and the baseline
- Sources and freshness
- Reading the findings
- The rules
- Why something was not flagged
- What the scan is not

## The window and the baseline
- `window_days` (1 to 30, default 7) is the recent window; the baseline is the days before it, of the
  length the result states. Each source is anchored on its own latest day of data, not on `today`.
- Quote the window and baseline lengths from the result when you describe a finding.

## Sources and freshness
- `sources` lists every ad platform with data: its last day of data, how far behind the freshest source
  it is and how far behind today. A source marked `stale` has not landed data recently.
- A stale source is a pipeline matter. Point to `get_data_source_health` for that source instead of
  reading its campaigns as anomalies. Its findings, if any, describe the period before it went quiet.

## Reading the findings
Read them in the scan's own order: what a finding says, then what an empty scan and a cause mean.

1. Report the **`findings`** worst first, as the tool orders them. For each: the `kind`, the
   entity (`source` and, for campaign-level rows, `campaign_name`), the window value against
   the baseline value, and `change_pct`. Label the two values by their **`basis`**: `daily_mean`
   (spend: mean spend per day in each period), `window_total` (revenue: the window's total
   against the baseline's daily mean times the window's days, a run-rate), `ratio` (ROAS and
   CTR over each whole period). Never call a window total a daily figure. `z_score` is present
   for spend findings only: how many baseline standard deviations the window's daily spend
   sits from the baseline's daily mean. `went_silent` means the entity spent through the
   baseline and has no rows in the window.

Keep the result's order, worst first, and check freshness before calling a silent campaign stopped.

1. When `findings` is empty: say that nothing crossed the rules over the window, and still
   report the sources' freshness; `entities_judged` says how many sources and campaigns were
   compared.
2. Explain, do not diagnose from nothing. A spend drop with a stable ROAS reads differently
   from a spend drop with a ROAS drop; say what the two figures show together. Reasons live
   outside the data (a paused campaign, a budget change, a tracking break): offer them as
   things to check, not as findings.

## The rules
`rules` names every threshold the detector used: the z-score cut for spend, the percent cut for ROAS,
CTR and revenue, the minimum baseline days and minimum daily spend an entity needs to be judged, the days
after which a source counts as stale, and the most findings returned. Quote them from the result when the
member asks why something was or was not flagged. Never quote a threshold from memory or an "industry"
one.

`total_findings` can exceed the findings shown: say how many were found and how many are shown.

## Why something was not flagged
- It did not cross the rules over this window: the change was smaller than the cut.
- It was not judged: too few baseline days or too little daily spend (the rules say how much).
- Its source is stale, so its latest days are not in the data.
- It is outside the window: ask whether to widen `window_days`.
Say which applies from the result; do not guess.

## What the scan is not
- Not incrementality: whether the spend was worth it is `get_attribution_report` or the model.
- Not a connector check: a failing sync is `get_data_source_health`.
- Every figure comes from the tool result; the window and baseline values, the change and
  the z-score are the warehouse's own. Do not compute a further statistic or quote a
  "typical" threshold.
- Fixing the cause (unpausing, budget changes, reconnecting a source) happens in the product,
  not through a tool.
