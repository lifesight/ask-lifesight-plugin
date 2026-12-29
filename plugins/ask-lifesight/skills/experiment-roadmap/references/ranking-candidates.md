# Ranking test candidates

A lift test is worth most where the model is least certain and the money is largest. Rank on the signals the
report carries, in this order, and say which signals decided each place.

## The signals
| Signal | Section of `get_mmm_report` | What it means |
|---|---|---|
| Unanchored | `calibration` | the channel's return is fitted from history, not measured by a test |
| Flagged | `attribute_quality` | the model itself distrusts the channel; the optimiser is cautious on it |
| Moves with another channel | `input_correlation` | the model cannot tell the pair apart; a test on one separates them |
| Large spend share | `roi_spend_share` | a wrong return here moves the most money |

## The order
1. Unanchored and flagged, with a large spend share.
2. Unanchored with a large spend share.
3. Unanchored and moving with another large channel.
4. Flagged but anchored: the anchor may be old or in a different window; say so, and rank it last.

Within a step, the larger spend share first, as the report gives it. A tie stays a tie: say both.

## Net of what exists
- A channel with a running test is not a candidate: list it under "already covered" with its stage.
- A channel with a completed, significant test and no anchor is a calibration to do on the Models page, not a
  test.
- A channel with a completed, non-significant test stays a candidate: the test was inconclusive. Say a new test
  would need a design that can detect a smaller effect, and that the product's design flow decides that.

## When a section is missing
- No calibration section (`unavailable`): say the model's anchors could not be read and rank on attribute
  quality and spend share alone, saying so.
- No attribute quality: rank on calibration and spend share.
- Neither: give the spend shares as returned and say the model's certainty could not be read; do not rank.

## What the roadmap never says
- How long a test should run, how many markets it needs, what it would cost or what lift it would find.
- That a channel "does not work". Uncertainty is not a verdict.
- A figure the report did not return.
