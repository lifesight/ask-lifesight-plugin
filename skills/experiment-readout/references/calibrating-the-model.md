# Calibrating the model with a result
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

The cockpit's "results are in — read out and calibrate" card asks whether a completed
experiment should become a calibration anchor on the champion model.

Answer it in three steps.

1. **Read the result** as the readout does. A significant lift on the primary KPI is the case for an anchor. A
   non-significant one is not: say so and stop.
2. **Check the model.** `get_workspace_context` for the champion, then `get_mmm_report` on it with `sections`
   `calibration`. If a row already anchors the experiment's channel from this experiment, the model is already
   calibrated on it: say so.
3. Recommend calibrating when the lift is significant and no anchor covers the channel; the
   anchor itself is set on the Models page (Diagnostics > Calibration), not by a tool.

Say where the anchor is set, and never that it was done.

## What calibration changes, in plain words
- Before: the channel's return in the model is fitted from history alone.
- After: the model is anchored to what the test measured in its markets and window, so its return for that
  channel rests on a measurement.
- It does not make other channels measured, and it does not change a plan until the plan is solved again on the
  recalibrated model.

## When not to recommend it
- The result is interim or the experiment is still live.
- The result is not significant.
