---
name: attribution-reconciliation
description: "Compare platform-reported ROAS with incremental ROAS (iROAS) across Google Ads, Meta Ads and TikTok Ads. Use for cross-channel marketing performance, “Which ads actually drove sales?”, “Is Meta overreporting revenue?” or “What is my true return on ad spend?” Compare platform attribution with causal attribution, marketing mix modeling (MMM) and lift test evidence where available in Lifesight. For weekly modeled contributions use weekly-performance-readout."
---
# Attribution reconciliation

Four numbers for one channel, read side by side, never averaged. Then, if asked, the campaigns under it.

## When to use
"Meta says 4x, the model says 2x", "is the platform's ROAS real", "what is the real return of Google",
"which campaigns were actually incremental", "which channels actually drive incremental sales", "are we over-crediting search".

## How
1. `get_workspace_context`: the channel names as the workspace spells them, the promoted plan's model, the
   KPI (revenue or a count such as conversions) and the currency.
   If the question covers every channel rather than one, start with `get_attribution_report` for the member's
   window (or the last 90 days, disclosed), with `level` `ACCOUNT` and `analyses` `incrementality` and
   `performance`. Then run step 2 only for a channel whose platform-reported and incremental figures are far
   apart, or one that report does not list.
2. `compare_channel_measurements` with `channel` (the workspace's spelling). Leave `model_id` blank for the
   promoted plan's model; give `start_date` and `end_date` only if the member named a window (both, or
   neither: the default is the last 90 days). This one call IS the analysis: it returns the `methods` (the
   model's contribution, the causal read, the channel's own reporting, the last completed lift test), each
   with its qualifier, the `spread` between them, whether they `disagree`, which to `plan_on` and why, and
   what `settles` it. The trust order is coded: a significant lift test, then the causal read, then the
   model, then the channel's own reporting. Fewer than three methods is no verdict: say which are missing.
   If the channel is not found, the result lists the `channels` it knows: offer those, never guess.
3. If the member wants the campaigns under the channel, or asks what was really incremental:
   `get_attribution_report` with `start_date` and `end_date` (both are required: the same window as step 2,
   or the member's), `analyses` `incrementality` and `performance`, `level` `CAMPAIGNS`. Add `pacing` for
   "are we on pace" (CAMPAIGNS or finer: ACCOUNT rows carry no pacing), `creatives` with `level` `AD` for
   which ads earned their spend. Ask for every analysis the question needs in one call: it is one read.
4. Read the result's `calibration`: it names the MMM model the incremental figures are calibrated against,
   or says they are platform-reported only. Say which, once. Read `freshness`: the figures refresh daily,
   so a plan promoted today may not be in them yet.
5. Draft, then `check_figures` with the draft.

## Reading it
- The channel's own reporting counts conversions it may not have caused; the causal read is the
  platform's incremental view; the model's return is fitted over its window unless a lift test calibrated
  it. A lift test with no return of its own is shown with its lift and significance but never moves the
  spread.
- Incremental against platform-reported is usually the most decision-relevant comparison on the page: a
  large gap means the platform claims credit for conversions that would have happened anyway.
- A workspace measured in conversions has no revenue to compare: its incrementality is in conversions and
  cost per incremental conversion. Use the KPI's own words; an incremental ROAS of zero there measures
  nothing.
- Amounts are in each source's currency. When the sources span currencies the result withholds totals
  across them: report per source, each with its currency, and never add them.

## Output
Open with the summary card (see How to draw): the read to plan on, each returned measurement as a tile with its
qualifier, and what would settle the disagreement. With one measurement returned, its tile is the answer: there
is nothing to plot it against, so skip the dot plot. Then:

1. One dot plot for the channel: one row per method (label and qualifier as returned), the value on a
   shared axis, the method to plan on highlighted, the spread as the result gives it in the caption with
   the model and window. Methods on different units (a lift percent against a return multiple) go in
   separate panels, never one axis.
2. Two to four sentences: which to plan on and why (from `plan_on`), how far apart the others sit, and
   what would settle it (from `settles`: a lift test on the channel, a calibration on the test that ran).
3. If the attribution report ran: incremental against platform-reported side by side per channel or campaign (paired horizontal
   bars, ranked by incremental), the level and window in the title. Pacing as a diverging bar per campaign
   (under-pacing one side, over-pacing the other), naming the campaigns at either end.

## Refuse
Averaging the methods; picking a "true" number of your own; trusting the channel's own reporting over an
incremental read; a verdict when the tool raised none; adding amounts across currencies; calling a
platform-reported change incremental; using an attribution budget split as a forward plan (that is
budget-reallocation, from the model's response curves).

## Go deeper
- references/reading-incrementality.md: before step 3, for levels, pacing in both directions, the top-ads
  floor, conversion-KPI workspaces and currencies.
- references/settling-a-disagreement.md: when the methods disagree or fewer than three answered, for what
  each method can and cannot tell you and what settles the gap.

## How to draw

- Show, then tell. Draw a result with a shape whether or not the member asked: one chart per point, titled with the finding, with two or three sentences around it. A result's `draw` line names the chart. A single figure or a status is a tile or a table, not a chart. Use an artifact where the host makes them.
- Open a plan, scenario, forecast or comparison answer with a summary card: the finding in one line, three or four returned figures as tiles with unit and window, the action, and the main caveat.
- Ask for the detailed response format only on the call whose result you will chart.
- Draw from the result's points or an embedded Lifesight artifact's data. Where they disagree on a unit, follow `provenance` and say so.
- Plot only returned points, labelled exactly as returned with unit and currency, named in the member's words and never by a field name. Never interpolate, extrapolate or label a spot between two points. No generated images: no check can read their figures.
- One unit per axis. A ROAS is a multiplier with no currency; a CPA is per outcome, lower is better. Across orders of magnitude, use a log scale or a panel each, and say which.
- Caption every chart with the model, the window and the tool; `check_figures` covers a chart's figures too. If data is missing, show a table and say what is missing.

## Rules that hold for every step

- Start with `get_workspace_context` if you have not this session: it names the workspaces, the champion model, its KPI, currency and data window, the promoted plan, today's date.
- Quote figures exactly as the tool results give them, with their unit and currency. The server computes totals, shares and deltas where they are given; quote those rather than computing your own.
- A `needs_input` warning is a question to put to the member with the options it lists, never a value to guess. A `no_data` warning is a fact to state, never a reason to call again with the same arguments.
- Before you show figures you did not read verbatim, call `check_figures` with your draft and show its `redacted_draft` if any figure is unverified.
- Every result carries `provenance`: which platform read each figure came from. Name the model and the window once, so the member knows what the figures rest on.

## Presenting Lifesight results in Claude

- Follow the user's format preferences. For rankings, lead with the summary card when the workflow allows it.
- Use the workflow's chart and the result's `draw` hint. Request `response_format` set to `detailed` when available for chart data. In Claude Code, use inline SVG or self-contained HTML when a chart is useful. If the client cannot display it, provide a labeled table.
- For count outcomes such as leads, show marginal cost per outcome instead of marginal ROAS. Name the experiment or model, date window and source tool. Never smooth the returned points.
- Before presenting a draft that quotes figures, run `check_figures` on the draft, including chart values and labels. Respect any redactions in the checked result.
