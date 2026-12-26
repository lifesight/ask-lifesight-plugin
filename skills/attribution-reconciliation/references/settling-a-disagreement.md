# Settling a disagreement between measurements

What `compare_channel_measurements` returns, what each method can and cannot tell you, and how to say
what would close the gap.

## The four methods
| Method | What it is | What it cannot tell you |
|---|---|---|
| Lift test | a geo experiment held markets out and measured the channel against them | anything outside its markets, window and spend level; a non-significant test is inconclusive, not zero |
| Causal read | the platform's incremental view of the channel over the window | it is observational, calibrated against a model only when the report says so |
| MMM model | the channel's return as the model fits it over its data window | fitted, not measured, unless a lift test calibrated the channel |
| Channel's own reporting | what the ad platform claims under its attribution window | it counts conversions it may not have caused; never the number to plan on when another answered |

Each row in `methods` carries its label and qualifier (uncalibrated, attribution window, confidence
interval, significance). Quote the qualifier with the figure, always.

## The verdict is coded
- `plan_on` names the method and why. The order is fixed: a significant lift test, then the causal read,
  then the model, then the channel's own reporting. Do not reorder it for a figure you prefer.
- `spread` is the server's ratio of the highest comparable return to the lowest. Quote it; never compute
  a spread, an average or a midpoint of your own.
- `disagree` is set only when at least three methods answered and the spread is past the server's band.
  With fewer than three, there is no verdict: name the methods that did not answer and stop there.
- A lift test with no return of its own (lift and significance only) is listed, never part of the spread.

## What settles it
`settles` says it in the result. Typical answers, in the member's terms:
- No lift test on the channel: run one. The experiment-roadmap playbook ranks where a test pays back.
- A significant lift test exists and the model is not calibrated on it: calibrate the model on that test
  (done on the Models page, Diagnostics then Calibration; not through a tool).
- The causal read and the model agree and the platform stands apart: the platform's attribution window is
  over-crediting; plan on the incremental read.

## Saying it
- Lead with which to plan on and why, then how far apart the others are, then what settles it.
- Name the model and the window once.
- Never call one number the "true" return. Every method answers a different question; the coded order
  says which one to act on.
