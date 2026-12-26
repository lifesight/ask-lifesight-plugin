# Telling the week's signals apart

A weekly readout mixes four kinds of signal. Each comes from a different read and means a different thing.
Name which kind a line is before saying what it means.

| Signal | Read | What it is | What it is not |
|---|---|---|---|
| A data issue | `get_data_source_health` | a source stale, failing or behind | a change in performance |
| An anomaly | `detect_spend_anomalies` | spend, ROAS, CTR or revenue past the rules against the entity's own recent history | a cause, or a view of incrementality |
| A modelled move | `get_mmm_report` (two weeks) | what the model attributes to the channel in each week | a trend, or a platform-reported figure |
| A card | `get_cue_cards` | something the product already raised for the member | new analysis to repeat |

## Order of reading
1. Data issues first. A channel fed by a stale source has a gap in its week: its movement is a data issue until
   the source is healthy again. Say which source and since when, as returned.
2. Then anomalies. An anomaly on a healthy source is an observed change; on a stale source it describes the
   days before the source went quiet.
3. Then modelled moves on the channels whose sources are healthy.
4. Then cards, pointed to, not repeated.

## When signals disagree
- An anomaly with no modelled move: the platform saw a change the model has not attributed (often a change in
  spend that did not move the outcome). Say both, explain neither beyond the reads.
- A modelled move with no anomaly: the change sits inside the entity's normal range. Say it as a move, not a
  break.
- A card that contradicts a read: the card may be older than the read. Name the card and the read's window.

## Settling a "why"
| The member asks | The read that settles it |
|---|---|
| Is the platform's reported return real | `compare_channel_measurements` (attribution-reconciliation) |
| Did a campaign stop or spike | `detect_spend_anomalies` with `source` named (anomaly-triage) |
| Is the channel past its best spend | `get_channel_saturation_curves` (saturation-and-headroom) |
| Is the data behind | `get_data_source_health` with `integration` named (data-health) |
| Should the money move | `start_budget_optimisation` (budget-reallocation) |

Reasons that live outside the data (a paused campaign, a budget change, a tracking break, a promotion) are
offered as things to check, never as findings.

## The week's dates
- Weeks come from `today` in the workspace context, as ISO dates, full weeks only.
- If the model's data window ends before the last full week, read the last two full weeks inside the window and
  say which weeks they are.
- Never pass dates outside the model's window: they return no data, and a no-data read is a fact to state, not
  a reason to call again with the same dates.
