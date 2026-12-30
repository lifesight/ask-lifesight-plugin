---
name: attribution-reconciliation
description: "Use for cross-channel advertising performance over a requested period, including Google Ads, Meta Ads and TikTok Ads, or to explain which ads drove incremental sales. Reconcile a single channel's platform reporting, causal attribution, marketing mix modeling (MMM) and geo lift tests. Use weekly-performance-readout for consecutive complete model weeks and budget-reallocation for forward plans."
---
# Reported and incremental performance

## Scope and dates
Use `get_workspace_context` for the authorized workspace, channel spelling, KPI, currency, model and today's date.
Resolve relative dates there. Keep one start and end date throughout. Use the requested period, including a
rolling thirty-day window when requested. Otherwise disclose the last 90 days. Identify missing sources and
partial coverage. Never silently substitute another period, account or workspace.

## Choose the read
- **Multiple named channels, all channels, or an unspecified channel comparison.** Start with one
  `get_attribution_report` using both `start_date` and `end_date`, `level` `ACCOUNT` and
  `analyses` `incrementality` and `performance` together. There is no model argument. Use the returned
  account or source rows for the requested channels. Read references/reading-incrementality.md for KPI
  and currency handling. Keep multiple accounts separate unless the report
  returns a channel total. Never present a workspace total as the requested subset. Do not fan out over
  channels. Only drill into a missing known channel, a material disagreement or an explicit follow-up.
- **One channel or a targeted drill-down.** Use `compare_channel_measurements` for that channel in the
  workspace's spelling, with the same dates. Use the promoted model by default. Keep the model estimate,
  causal read, platform report and latest completed lift result separate. Show the returned qualifications,
  significance, windows and confidence intervals. Use `plan_on`, `spread` and `settles` only when returned
  and comparable. A significant lift study, causal read, model and platform reporting can have different
  denominators. Never rank incompatible returns or turn an attribution estimate into experimental evidence.
  With fewer than three methods or no verdict, explain what is missing. Never average
  methods or turn a lift percentage into a return. For an unknown channel, offer the returned names.
- **Explicit requests for finer detail.** Read references/reading-incrementality.md. Use `CAMPAIGNS`
  for campaigns or pacing, adding `pacing` when requested. For individual ads use `AD` with `creatives`.
  Use `get_attribution_report` with both dates and request the needed analyses together. A general question about incremental sales
  does not require a campaign read. For conflicting evidence see references/settling-a-disagreement.md.

## Evidence and output
- Read `calibration` and `freshness` before interpreting the report. Name the reported model or plan,
  dates and limitations. With platform-only data or missing calibration, show reported results and label
  incremental returns unavailable. Never infer causality from a reporting gap.
- For a revenue KPI compare returned platform ROAS and incremental ROAS (iROAS) as multipliers,
  with spend, revenue and conversions where provided. For a count KPI use incremental conversions
  in the KPI's own terms and spend per incremental outcome. Suppress placeholder zero iROAS.
  Keep different currencies, windows and measurement bases separate. Never reconstruct missing totals,
  calculate ratios from rounded amounts or treat missing data as zero.
- Verify the complete draft, including chart values, with `check_figures` before displaying figures.
  Use `redacted_draft` for unverified figures. If verification fails, omit unchecked amounts.
- For comparable account rows show a side-by-side table and paired horizontal bars of reported and
  incremental results with sources, units and period. For one channel use the method comparison and
  explain disagreements. With only one measurement, show a single value and the limitation.
  Do not request a save, promotion, budget change or new experiment to answer a measurement question.

## Rules that hold for every step

- Start with `get_workspace_context` if you have not this session: it names the workspaces, the champion model, its KPI, currency and data window, the promoted plan, today's date.
- Quote figures exactly as the tool results give them, with their unit and currency. The server computes totals, shares and deltas where they are given; quote those rather than computing your own.
- A `needs_input` warning is a question to put to the member with the options it lists, never a value to guess. A `no_data` warning is a fact to state, never a reason to call again with the same arguments.
- Before you show figures you did not read verbatim, call `check_figures` with your draft and show its `redacted_draft` if any figure is unverified.
- Every result carries `provenance`: which platform read each figure came from. Name the model and the window once, so the member knows what the figures rest on.
