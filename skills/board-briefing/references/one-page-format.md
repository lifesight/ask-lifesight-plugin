# The one-page format

Leadership reads the tiles and the first sentence of each statement. Each must stand on one read.

## The five statements

| Statement | Read it rests on | Say it like |
| --- | --- | --- |
| What marketing drove | `get_mmm_report` `incremental_revenue` | "Paid media drove X of incremental revenue over the window." |
| Where the return is highest | `get_mmm_report` `roi_spend_share` | "Channel A returns the most per unit of spend." |
| Where spend and return diverge | `get_mmm_report` `roi_spend_share` | "Channel B takes a larger share of spend than of return." |
| What the plan in force changes | `get_saved_plans` | "The promoted plan moves spend from B toward A." |
| What was proven by test | `get_geo_experiments` `results` | "A geo test confirmed a lift on channel C." |

Drop a statement whose read is unavailable; never fill it from another read. Fewer than five is fine.

## Translating model terms

- Incremental revenue: revenue the model attributes to marketing beyond what would have happened without it.
  On a count model, say incremental leads, orders or sign-ups by the KPI's label.
- ROAS: return per unit of spend, a multiplier ("returns X per unit spent"), never a percent.
- Contribution: the share of the outcome the model attributes to a channel.
- Spend share against return share: the channel's share of spend beside its share of the incremental outcome.
- A plan: a budget split the model recommends over a window; promotion makes it the one the team plans against and
  moves no money.
- A geo test: some markets received the change and matched markets did not; the lift is the measured difference.

## What each read can and cannot support

- The model report describes the window it was read over, inside the model's data window. It is not a forecast and
  not this week.
- A plan's figures are a forecast over the plan window, not a result.
- A test's lift counts only if the platform flags it significant; otherwise say the test was inconclusive and give
  the estimate with its p-value, not as proof.
- A section the report could not produce is a caveat, not a zero.

## Layout

1. Title: the workspace and the window.
2. KPI tiles: at most four returned figures, each with unit and window.
3. The statements.
4. One chart, titled with the finding.
5. Caveats: the model and its window, missing sections, a stale plan, an inconclusive test.
