# The plan report

How to present an optimisation so the member never has to ask for more. Call `start_budget_optimisation` (or read
`get_budget_optimisation`) with `response_format` `detailed` when the member wants the full table or a chart;
concise carries the headline per channel.

## Which figures you may write

Use the returned spend amounts in the model currency, with two decimal places for INR.
Quote the server's weekly and monthly totals. Never sum a shortened table, redistribute
a difference, or substitute the requested budget for the solved spend. If the result
shows a gap, report it with the budget note. Keep count KPIs and percentages in their
own units and precision.

1. A field of the result, verbatim.
2. A total, share or difference the result already carries (the server computes them: quote them).
3. Nothing else. No estimate, projection, sensitivity, best or worst case, year-over-year or "industry" figure.
   When a section below asks for something the result does not carry, write N/A or one line saying what would be
   needed.

## What the result carries

- Totals: today's total spend and the optimised total, today's outcome and the optimised outcome, and the
  efficiency before and after (ROAS on a revenue model, CPA on a count model), with a budget note when the budget
  could not be placed.
- Per channel: the console's label (`channel_label`) and the model's own name, today's spend, the optimised spend,
  the delta and the delta percent, today's outcome and the optimised outcome, the share of the total budget,
  incremental ROAS today and in the plan, marginal ROI, saturation level and headroom.
- The defaults the solve took (`defaults_taken`), when it took any: disclose them.
- The forecast, pacing and worksheet sections, when they were asked for.

Deltas, percentages, shares and ROAS are **already computed** — read them, never recompute.

## Naming

- **The KPI.** Read it from the result, never assume revenue. Every outcome figure is in the model's KPI: call it
  by the KPI's label ("Revenue", or "Leads", "Orders" on a count model). A count carries no currency.
- **Efficiency.** ROAS on a revenue model, CPA (lower is better) on a count model. Never quote a ROAS for a count
  model or a CPA for a revenue one: leave the row out, do not write N/A for it.
- **Channels.** Print the console's label, never the model's identifier, which belongs only in tool arguments.
- **The model.** Name it by its display name, once, with the horizon and the currency.

## Saturation, headroom and marginal ROI

Saturation level is a channel's current outcome as a percent of its response curve's ceiling; headroom is the
percent more that ceiling allows. Both are N/A when the curve could not be read, and the channel's row carries a
note saying why: relay it. Headroom is the distance to a ceiling no finite spend reaches: describe it as room left
on the curve, never as growth a budget would deliver.

## Layout

1. **Headline**: the outcome change in the KPI and the efficiency change, as returned.
2. **The optimised mix**: every channel, every column above. Never `---` in a cell: the number, N/A when the
   platform returned none, zero as zero. Never truncate the table.
3. **The why**: the largest moves explained from marginal ROI, saturation and headroom, with the curves drawn.
4. **What to watch**: the budget note, the defaults taken, a channel the result flags.
5. **Forecast** (when asked): the outcome over the horizon as a headline tile, and the monthly forecast as a line
   with its band where the result carries one.
6. **Next steps**: save, compare budgets, phase it week by week.
