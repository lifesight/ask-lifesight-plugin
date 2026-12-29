# Fixing a source, and what waits on it
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

What each health state means, what the member does first, and what keeps working while a source is
down. Read with `get_data_source_health`.

## The states
| `health` | Means | What to do first |
|---|---|---|
| live | data is flowing | nothing; if rows dropped, see "Fewer rows" below |
| stale | the connection works, but no new ads data since the last day shown: the data stopped arriving or the ads stopped running | read its sync history: failing or empty runs are the pipeline; good runs with rows mean checking the ad platform for ads still running |
| attention, auth error | the connection's credentials no longer work | the member who connected the source reconnects it in the Lifesight console under Data, then Integrations |
| attention, failed sync | the last run failed (its `error_code` and detail say how) | retry the sync from the same page; if it fails again with the same code, raise it with support with that code |
| attention, transformation error | data arrived but could not be mapped | check the source's field mappings on the same page |
| setup | authorised, not yet flowing | finish setup: choose the accounts and map the fields |
| paused | a member paused it | resume it on the same page if it should be running |

Say which row applies from the state and the error code the result returns, never from a guess.
- Connecting, reconnecting, retrying a sync or changing mappings happen in the product UI, not
  through a tool.

## Fewer rows
The latest run's rows against the earlier runs in `sync_runs`:

1. **Fewer rows than usual**: compare the latest run's `total_rows` with the earlier runs the
   tool returned. State the two figures side by side; the difference and the share of the
   drop are derivations of those two platform figures. If the connector reports healthy, the
   shortfall is upstream of the sync (the platform's own data), not a pipeline failure.

An upstream shortfall is an anomaly-triage question: `detect_spend_anomalies` for that source.

## What keeps working while a source is down
- Models: they keep the data they were trained on. The champion's data window (from `list_mmm_models` or
  `get_workspace_context`) shows the last day it saw. A source down for longer than the gap between that
  day and the next training starves the next model, not this one.
- Plans: the promoted plan and saved plans (`get_saved_plans`) keep their allocations. Pacing against
  them reads recent spend, so a stale source makes its channel look under-paced when it may not be.
- Attribution and anomalies: they read recent days, so they feel a gap first. A stale source's campaigns
  are never anomalies.
- Cue cards: the product raises a connector card (`get_cue_cards`); its actions stay in the product.

## Limits
- Token expiry is not exposed by the platform: an "about to expire" question can only be
  answered with the current state (healthy or auth error).
- Rows and times are the platform's own counts and timestamps. There is no expected value, baseline or
  anomaly score on a source's health: do not invent one.
