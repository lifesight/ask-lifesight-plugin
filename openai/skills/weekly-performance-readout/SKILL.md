---
name: weekly-performance-readout
description: Compare complete weeks by channel, lead with data freshness gaps and verify the figures before answering. Use for weekly readouts, Monday summaries and questions about what moved.
---
# Weekly performance readout

## When to use
"What moved this week", "give me the Monday summary", "how did last week go by channel".

For a rolling period such as the last thirty days, a single reporting window across ad accounts,
or reported ROAS versus incremental ROAS (iROAS), use attribution-reconciliation. Preserve the requested
dates. Do not substitute a pair of model weeks. For a weekly count KPI, report outcomes and CPA when
available. Never label counts as revenue or ROAS.

## How
1. `get_workspace_context`: identify the champion model, KPI, currency and data window. Check whether the requested weeks are fully covered. If they are outside the window, state the coverage gap first and offer the two most recent consecutive complete Monday-to-Sunday weeks the model does cover. For a general weekly readout, use those latest covered weeks and state their dates. If there are fewer than two complete weeks, report available coverage without a week-to-week comparison.
2. `get_mmm_report` for the champion with `sections` `contributions`, `incremental_revenue`, `roi_spend_share`, `platform_spend`, twice: pass explicit `start_date` and `end_date` for each covered week. Use the same model and sections for both reads. Report a change figure only when the tools return it.
3. `get_data_source_health`: flag stale or failing sources before interpreting channel movement. Freshness gaps limit the interpretation. Compare source coverage and the model window before attributing a cause.
4. Use `detect_spend_anomalies` for recent spend signals when its reporting window is relevant. Match the dates and seek corroborating source or platform data before interpreting the cause. Keep later anomalies separate from the covered weeks.
5. If a product alert is relevant, use `get_cue_cards` and point to the card.
6. Before answering, always call `check_figures` with the complete formatted weekly comparison as `draft`, even for verbatim figures. Run it after both report reads and the freshness check, in the same workspace and thread. Include only the proposed Lifesight answer. If any figure is unverified, show the returned `redacted_draft` without restoring omitted values. If verification fails or the redaction is missing, omit the unchecked figures and explain the gap. Do not add new numbers after checking.

## Output
Lead with material freshness gaps before the chart. “Live” is a connection status only. Never infer fresh data, spend flowing or a successful sync from Live, integration updates or historical spend. Where the last successful sync is missing, explicitly say “last successful sync unavailable” alongside the affected sources, even for Live sources. Report any failures separately. For two covered weeks, use Python to render an inline grouped bar chart of spend by channel, one bar per week. Label both date ranges and the spend currency. Use only the two matching reports. Show a compact Markdown table with both weeks side by side, keeping spend, incremental outcome and cost per outcome in separate rows with their own units. Keep the KPI off the spend axis.

For inline readability, use constrained layout, a short title with padding and at least 20% space above the tallest bar. Put the week legend outside the plotting area. Use channel names on the category axis and units on the value axis. No bar-end labels or numeric annotations on the bars. Put exact values in the table only. Close with one observation and one action. If either week lacks usable data, explain the coverage gap and skip the chart.

## Refuse
Ranking channels by a figure the report did not carry; calling a one-week change a trend; a figure without its unit and window.

## Rules that hold for every step

- Start with `get_workspace_context` if you have not this session: it names the workspaces, the champion model, its KPI, currency and data window, the promoted plan, today's date.
- Quote figures exactly as the tool results give them, with their unit and currency. The server computes totals, shares and deltas where they are given; quote those rather than computing your own.
- A `needs_input` warning is a question to put to the member with the options it lists, never a value to guess. A `no_data` warning is a fact to state, never a reason to call again with the same arguments.
- Every result carries `provenance`: which platform read each figure came from. Name the model and the window once, so the member knows what the figures rest on.
