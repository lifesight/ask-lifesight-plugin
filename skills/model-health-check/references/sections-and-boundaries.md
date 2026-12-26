# Report sections and boundaries
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

Every section of `get_mmm_report` is fetched together in one call: ask for everything the question needs at
once. Dates outside the model's own data window return no data.

- Date-scoped reads accept `start_date` / `end_date` but no longer require them — omit them
  and the model's own data window is used. Ask the member for a period only when the question
  is genuinely about one ("how did Q2 do"), not to satisfy an argument.

## Which section answers what
| The member asks | Tool and section |
| --- | --- |
| Share of effect / contribution % | `get_mmm_report` `contributions` |
| How each channel's contribution changed over time, contribution trend by period | `get_mmm_report` `contribution_trends` |
| "Incremental revenue/impact each channel drove" | `get_mmm_report` `incremental_revenue` |
| "ROI by channel", "spend share" (modelled) | `get_mmm_report` `roi_spend_share` |
| "Marginal ROAS", "mROAS by channel" | `get_mmm_report` `marginal_roas` |
| "Direct vs indirect effect", mediation, propagation, halo, cannibalisation, interaction between channels, "how do channels affect each other" | `get_mmm_report` `sem_effects` |
| "Immediate vs carryover / adstock" | `get_mmm_report` `immediate_vs_carryover` |
| "How have I been spending" (past spend) | `get_mmm_report` `platform_spend` |
| Impressions / clicks / engagement | `get_mmm_report` `platform_engagement` |
| "Do channels move together", multicollinearity | `get_mmm_report` `input_correlation` |
| Trend / seasonality | `get_mmm_report` `decomposition` |
| "What drives revenue", the causal structure | `get_mmm_report` `causal_structure` |
| Valid channel names to filter by | `get_mmm_report` `platform_filters` |
| "Is the model accurate" | `get_mmm_report` `accuracy` |
| "Is the model reliable", holdout performance | `get_mmm_report` `backtests` |
| "Is the model calibrated", lift-test anchors per channel | `get_mmm_report` `calibration` |
| "Can I trust the model on channel X", which channels need a lift test, why the optimiser is cautious on a channel (the model's own attribute-quality flags; not the attribution module) | `get_mmm_report` `attribute_quality` |

- **Spend and engagement are one read.** `platform_spend` and `platform_engagement`
  return the same Data-tab payload; ask for one, and answer both questions from it.

## Every section has a status
- A section the platform could not produce is `unavailable` with its `error_message`. Name it; the others still
  answer.
- A section returned but missing one part (a typed curve, an effect) says so in its own note: relay it.

## Halo and interactions (sem_effects)
The `sem_effects` section returns `effects`, one per paid channel. Answer from their fields:

- **How much is halo.** `direct_share_pct` and `indirect_share_pct` split the channel's
  `total_effect`; each of `paths` is one halo route the model estimated through a `mediator`,
  with its `path_coefficient`, `path_effect` and `path_share_pct`. When the shares are null,
  relay `shares_note` and give the amounts, never compute a share yourself. An empty `paths` has a `paths_note` too: relay it, never describe a halo the
  model did not estimate. `received` is the halo other channels send into this one.
- **Cannibalization and synergy.** `interactions` lists the channel's pairs with other paid
  channels graded synergy or cannibalization, strongest first. The `interaction_factor` is a
  correlation gap, not an amount and not a direction (`interactions_note`): say which channels
  move together or against each other, never that one takes a figure from the other. A
  negative `sign` on a path is a halo that subtracts. `interactions` null means the read
  failed: say so.
- **How sure.** `efficiency` is the channel's iROAS (iCPA on a count model) with the platform's
  interval. When `at_floor` is true the bounds are the platform's minimum width, not the model's
  uncertainty: relay `note`, and never give the interval a confidence level. `total_interval` is
  null: there is no interval on an effect.
- `sem_note` set means the latest SEM run is not complete: the effects are the previous run's.

## Boundaries that are easy to blur
- **Modelled ROI ≠ campaign ROAS.** `get_mmm_report` is model output. Raw ad-platform
  performance is a different domain.
- **Measurements disagree.** Ad-platform performance is `get_attribution_report`; why it and the model
  disagree is `compare_channel_measurements`.
- **Reporting is not acting.** A marginal ROAS here does not say where to move money. That is a solve:
  `start_budget_optimisation`.
- **Past is not future.** `platform_spend` is history. A forward plan is a solve.
- **The response curves section is an index shape.** Never read money off it; a channel's curve in money is
  `get_channel_saturation_curves`.
- **Fit is not calibration.** A model can fit well and still have no lift-test anchor on its biggest channel.
