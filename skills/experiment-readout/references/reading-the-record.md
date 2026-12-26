# Reading the experiment's record
<!-- Generated from the pack skills by scripts/build_mcp_playbooks.py: edit the template in src/mia/mcp/skills/_method/ or the fenced section it includes, never this file. -->

`get_geo_experiments` with an `experiment_id` returns the experiment's record beside the sections you asked
for. Read it before the result: it says what the result is.

`experiment` is the record, read verbatim from the platform:

- **Why it was run:** `hypothesis_preset_id` (a preset id such as `go-dark`, or a preset's
  title), `hypothesis_custom_text` (the member's own words, often empty) and each cell's
  `hypothesis`. State it when you introduce the experiment; never invent one when all are empty.
- **What it was designed on:** `input_start_date` to `input_end_date`, the pre-treatment window of uploaded data
  the markets were chosen from. A weekly experiment (`date_agg` weekly) can write them as a year and a week
  number instead of a date. This is not the treatment window, which runs between the record's start and end
  dates.
- **Where it stands:** `status`; `promoted` (the member marked the experiment for use; say it is
  promoted, nothing more); `pending_measurement_id` (a lift measurement is being calculated
  right now, so results may change shortly: say so). Its value names the measurement being
  calculated, never a finished one: `completed` is the final treatment read, `post_completed`
  the post-treatment read, `interim_<n>` an interim read.
- **Why it failed:** `failed_reason` is set only when `status` is `FAILED` or
  `POST_TREATMENT_FAILED` (null otherwise), and is the platform's own error text: give it in plain words. An
  experiment that failed at market selection has no results or designs, so the report comes
  back `no_data` with `experiment` still attached and a message that leads with the failure:
  say that the experiment failed and why, and do not call the report again. One that failed
  while measuring keeps the results read before the failure: report them as that earlier
  measurement's, and say the later one failed.

The experiment's `status` is one of the platform's stages: `DRAFT` through `POST_TREATMENT_COMPLETED`, or
`FAILED`, `POST_TREATMENT_FAILED`, `ARCHIVED`.

## A live experiment (the progress section)
Ask for `progress` whenever the experiment may be live.

`progress` describes an experiment that is live (running, waiting for data or for
confirmation, being measured, or in its post-treatment period): its `status` is "ok". For a
finished, failed, scheduled or draft experiment its `status` is "not_applicable": it still
gives the `stage` and the measurements, but no day count or alerts, and there is no live
progress to report.

- Lead with where it stands: `stage`, and while the treatment runs or waits to be measured the
  day count, `days_elapsed` of `total_days`, the platform's own count to today.
- `stage` COMPLETED here means the treatment has been measured (those results are final for the
  treatment) and post-treatment data is still being collected until
  `experiment.post_treatment_end_date`. Once `days_elapsed` passes `total_days`
  the treatment has ended and the experiment is waiting to be measured: say that, never "day 23
  of 20".
- `measurements` lists what has been measured so far and `latest_measurement` names the newest.
  While the experiment is in treatment, `results` are that latest measurement's, an interim read
  (`interim_<n>`): call them interim and provisional, never the experiment's result. With no
  measurement yet there are no results: say the lift has not been measured, never that there is
  no lift.
- When `experiment.pending_measurement_id` is set, a measurement is being calculated right now;
  the results may change shortly.
- `alerts` lists what the platform sent (often none): repeat them as the platform worded them.
- Do not judge whether it is too early to tell: the platform gives no such verdict. Say what has
  been measured, its p-value, and how much of the treatment has run.

## Finding the experiment
- Names match on any part. Channels match as the platform names them, and Meta and Facebook are different
  names.
- Filtering by `status` `COMPLETED` finds experiments with a final treatment read; `POST_TREATMENT_COMPLETED`
  those with a post-treatment read as well.
- The list's rows carry no lift. A lift comes only from the report on one experiment.
