# Reading the Incrementality matrix
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

What `get_creative_performance` returns, field by field, and what each can and cannot support.

## Two reads of one model

- **The tactic list** (data.tactics): the tactics the model resolved.

**Check `has_tactics` before you call them tactics.** When it is false the list is
CHANNELS — the model resolved no tactic breakdown and the platform fell back. Say so:
"this model breaks down by channel, not tactic" is the honest answer, and presenting
channels as tactics tells the member their data is finer grained than it is.

`source` names where the list came from. `variables` carries the model's own variable
detail; use it when the member asks what sits behind a tactic.

- **The Incrementality tab** (data.spend): one cell per tactic, channel and asset type (image or video), over the creative snapshot's last three months. It is only present when the spend read was asked for (the default).

## Is the matrix judged at all

**Check `matrix_status` first.** Anything but `ok` means the cells could not be judged, and
`note` says why in words (no snapshot yet, taxonomy tactics not set up, the model's marginals
unreadable): give the member the note, never read an empty matrix as no spend.

The reasons the platform gives:

- no model: the platform could not read the model. Check it is a current champion.
- no snapshot: no creative snapshot covers the workspace's ads yet, so there are no cells.
- taxonomy not configured: no ad carries a tactic while the model is measured by tactic. Setting up taxonomy tactics in the product is the fix.
- channel mismatch: the ads could not be linked to the model's variables; each cell's reason says why it needs data.
- marginal returns unavailable: the cells carry spend but no verdict.

Give the note, not a reading of empty cells. Nothing here can be fixed by calling again.

## One cell

- Reported figures: `spend` and attributed revenue, the ad platforms' own over the snapshot window, in the model's currency. They are reported, not incremental, and never a modelled contribution.
- The model's marginal return: the marginal ROAS on a revenue model, the marginal CPA on a count model (spend per outcome, lower is better). `lens` says which one the tab uses.
- The verdict: `state` is synergy, drag, neutral or cannibal (how the tactic's creatives move with the rest of the mix), and `action` is scale, refresh, move or stop. Quote both as returned; never derive one from the other.
- `row_level`: tactic, or channel. A channel-level cell is a whole channel, because no ad forming that row carries a tactic, even when `has_tactics` is true because some other ad does. Say so in the row.
- `display` needs data: the cell has no verdict, and `reason` says why (too few ads in the format, no marginal return for it, and so on). Show the reason in place of a verdict.
- A cell marked hidden has fewer than two eligible ads in that format: leave it out of the table and say how many were left out.
- Saveable: the budget the tab marks as recoverable from the cell. A null saveable is unknown, never zero.

## The header tiles

`tiles` are the tab's own totals: active spend, incremental revenue or conversions, the budget marked saveable, and how many tactic pairs read as synergy, drag or cannibal. A null tile carries its reason in `null_reasons`: give the reason, never zero. A tile marked partial was computed from part of the cells: say it is partial.

Never add cells into a total of your own: the cells cover image and video ads of the last three months, not the workspace's spend.

## The period

The cells are judged with the model's marginal returns over the last twelve months by default; `spend_period` takes three, six or nine instead. A shorter period reacts faster and rests on less history. The snapshot window of the spend does not change with it.

## What this cannot answer

- What a tactic or channel drove: `get_mmm_report` with `sections` `contributions`.
- The best single ads by incremental return: the attribution report at ad level (attribution-reconciliation).
- Changing a tactic mapping, a taxonomy or a model: nothing here writes; that is done in the product.
