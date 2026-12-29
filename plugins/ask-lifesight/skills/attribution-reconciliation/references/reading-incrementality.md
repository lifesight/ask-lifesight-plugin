# Reading an incrementality report
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

How to read `get_attribution_report` once the channel-level comparison is done and the member wants
to see under it.

## Contents
- Window and level
- Pacing reads both ways
- Incrementality
- A workspace measured in conversions
- Currencies
- Top ads and the spend floor
- Saturation and budget split in this report
- What this report is not

## Window and level
- `start_date` and `end_date` are both required. Turn "since the start of last month" into a start and
  `today`; never send one without the other. State the window you used in the answer.
- The report scopes itself to the workspace's active plan and its period. There is no model argument:
  the result says which model the figures are calibrated against in `calibration`. Name the plan or model
  the result shows, not the newest one you know of: the figures refresh daily (`freshness`).

`level` controls granularity: `ACCOUNT` → `CAMPAIGNS` → `ADSET` → `AD`.

- Pacing needs **CAMPAIGNS or finer** — ACCOUNT rows generally carry no pacing fields.
- Creative ranking needs **AD**.
- Start at CAMPAIGNS unless the question is explicitly about creatives or accounts.

Name the level in the answer: "top ads last 30 days at ad level" and "top campaigns this quarter" are
different answers, and members conflate them.

## Pacing reads both ways
Ask for `analyses` `pacing` at `CAMPAIGNS` or finer.
- **Pacing figures come from the platform, already computed** — the same ones the console
  shows. Report them as given; deriving your own would make the agent and the dashboard
  disagree.
- **Pacing** reports both directions. Underpacing is money not spent; overpacing is money
  spent faster than planned. Report whichever the member asked about, but don't ignore the
  other — a "nothing is underpacing" answer is misleading if three campaigns are 40% hot.

## Incrementality
Ask for `analyses` `incrementality`.
- **Incrementality** compares platform-reported revenue with incremental revenue. A large gap
  means the platform is claiming credit for conversions that would have happened anyway. This
  is usually the most decision-relevant number on the page.
- Quote the incremental factor, incremental return and platform-reported return as the result gives
  them. A return is a multiplier. Never compute a factor from two figures yourself when the result
  carries it.
- When `calibration` says no model calibrates the figures, they are platform-reported, not calibrated:
  say so before reading anything as incremental.

## A workspace measured in conversions
- **A workspace measured in conversions** (leads, sign-ups; `incrementality.kpi` names it) has
  no revenue to compare: its incrementality is incremental against platform-reported conversions
  (`total_i_conversions`, `total_p_conversions`) and the cost of an incremental one
  (`aggregate_i_cpa`, each row's `iCpa`), with its incrementality factor in conversions
  (`aggregate_i_factor_conversions`). Asked for incremental revenue, the incrementality factor or
  iROAS, report these equivalents in the KPI's words; its iROAS of zero measures nothing.

## Currencies
- **Currencies.** Each source's spend is in its ad account's currency, and every report gives each
  source's totals in `incrementality.by_source`, each with its currency. When
  `incrementality.currencies` names more than one, or `unknown_currency_sources` names a source
  whose currency could not be read, the workspace totals are withheld (a total of zero stands:
  zero is zero in any currency): report them per source, each with its currency, and never add
  them together.
- Never convert between currencies either.

## Top ads and the spend floor
- `analyses` `creatives` with `level` `AD` ranks ads. A minimum spend floor keeps an ad with tiny spend
  and one lucky conversion from ranking first: `min_spend` and `min_share_floor` set it, `top_n` the
  count. Pass them only when the member asks.
- If the member asks why an ad is missing, the floor is the likely reason: say so.

## Saturation and budget split in this report
Ask for `analyses` `saturation`; the floor is `target_roas`, passed only when the member names one.
- **Saturation** is computed from each channel's marginal ROAS against a target ROAS
  floor (default 1.0 — the next dollar should at least return a dollar). A channel below the
  floor is at diminishing returns.
- `analyses` `budget_allocation` (needs `target_budget`) splits a budget across what is already running,
  from observed performance. It is not a forward plan: a plan for next quarter comes from the model's
  response curves through `start_budget_optimisation`. Say which one the member is looking at.

## What this report is not
- It is observed incremental performance of live ads, not the MMM. What the model says a channel drove
  is `get_mmm_report`; a measured lift is `get_geo_experiments`.

Every number here comes from the platform read or from the deterministic analytics computed
over it. Prefer the rates, gaps, lifts and shares the tools return; a total or a difference of two returned figures is fine when stated with its inputs, an estimate never is.
