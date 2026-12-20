---
name: data-health
description: Use for data freshness, stuck sources, authorization, sync failures and setup. For workspace health, list every source including healthy ones in the first reply.
---
# Data health

Every source's state, then the one that matters, then what its gap dulls downstream and what to do
first.

## Workspace-wide freshness

1. Call `get_workspace_context`, then immediately call `get_data_source_health` without an integration filter. Use the workspace list. Only drill into sync history if the member asks about a specific source or its runs.
2. Keep the inventory read’s `data.visual` for the complete interactive source table. A later cue-card read must not replace this reference. Include every integration in the inventory, one row per record, including live, paused, setup and attention sources. Preserve duplicate display names.
3. Use these five columns in order. **Source | Health | State | Integration updated | Last successful sync**. Keep timezone information. `updated_at` belongs only in Integration updated. Use unavailable for a missing time. An update, an active state or a model's data window cannot establish the last successful sync.
4. Read `get_cue_cards` once after the health read for corroboration. Use the inline cards when provided. Never replace the source list with cards. If cards are unavailable, report the health results anyway.
5. Verify the inventory row count against `data.total`. If truncated or incomplete, disclose the gap and never imply full coverage. Call `check_figures` on the draft and use the checked result.
6. For a complete verified inventory with `data.visual` and the embedded display tool available, call it once with the inventory’s exact `result_ref` and `version` before replying, unless the member requested text only. The paginated Source health table fulfills the full inventory requirement. Lead the reply with total, live, attention and setup counts, then name the stuck sources. Do not repeat the interactive table in Markdown.
7. Native fallback only. If the view is unavailable or fails, or the member requests text only, copy `data.source_table` when present. Otherwise build a complete Markdown table from the returned `data.integrations`. Check its row count excluding the header. Never substitute a few examples for healthy rows.

## When to use
"Is the data fresh", "is the Meta connector working", "why is Google missing from the report", "did the
sync run", "why did fewer rows land yesterday", "what breaks if this source stays down".

## Individual source or sync history

Use `get_data_source_health` with `integration` and the exact name from the list. Ask for clarification if ambiguous. Request `response_format` detailed for every run. Read `sync_runs`, `last_successful_sync` and `last_failed_sync`. Report the latest failure code when present. When asked about downstream impact, use `list_mmm_models` and `get_saved_plans` for the affected channel.

## Reading it
- A broken source does not stop the models or the promoted plan: they keep working on the last good data,
  and the gap widens every day it stays broken. Say which channel the source feeds.
- Fewer rows than usual: put the latest run's `total_rows` beside the earlier runs returned, both figures
  as returned. If the source reports healthy, the shortfall is upstream of the sync (the ad platform's own
  data), not a pipeline failure.
- A stale source dulls attribution and anomaly reads first (they read recent days); the model feels it
  only at its next training.

## After the table

Name the stuck sources and explain the next action for each failure type. For a requested source history, show rows landed by run from oldest to newest and mark the short run. For a workspace inventory, the complete status table and returned counts are the visual. Skip charts for that request. For an explicit sync history with multiple dated observations, render an inline chart of returned rows by run and include the supporting table.

## Refuse
Saying the data is fine when a source's health was not returned; guessing when a sync will run or when a
token expires (the platform does not expose expiry: answer with the current state); inventing an
expected row count or a baseline; claiming to reconnect, retry or remap anything (those happen in the
product).

## Go deeper
- references/fixing-a-source.md: when a source is in attention, setup or paused, or the member asks what
  to do or what stops working downstream.

## Rules that hold for every step

- Start with `get_workspace_context` if you have not this session: it names the workspaces, the champion model, its KPI, currency and data window, the promoted plan, today's date.
- Quote figures exactly as the tool results give them, with their unit and currency. The server computes totals, shares and deltas where they are given; quote those rather than computing your own.
- A `needs_input` warning is a question to put to the member with the options it lists, never a value to guess. A `no_data` warning is a fact to state, never a reason to call again with the same arguments.
- Use the `redacted_draft` from `check_figures` if any figure is unverified.
- Every result carries `provenance`: which platform read each figure came from. Name the model and the window once, so the member knows what the figures rest on.
