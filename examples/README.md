# Examples

All tasks are fictional. Times are in one timezone. These files are the
reference scenarios for the demo page, the skill, and the validator.

Run any of them with:

```sh
python3 ../skills/otterly-daily/scripts/validate_plan.py scenario-a.json
```

## A — one afternoon plan (`scenario-a.json`)

> It's 13:00, I finish at 18:00. I'm out 13:30–15:30 and need 30 minutes
> of rest when I get home. First I'll spend 15 minutes picking three
> portfolio pieces. The AI can start at 13:30; once it has my picks it
> drafts captions (45 min), then organises workshop signup questions
> (25 min). I need 20 minutes to pick final captions, done by 17:00.
> Plan my time and the AI's, and list what each handoff must show.
> Planning only.

Expected: **valid**. Human added work 35 min, AI planned work 70 min.
The two lanes run in parallel while the user is out; the 13:15–13:30
gap stays empty on purpose.

| Time | Who | Task |
|---|---|---|
| 13:00–13:15 | You | Pick three pieces; hand over three IDs and one requirement |
| 13:30–15:30 | Fixed | Out — no review work |
| 13:30–14:15 | AI | Long/short captions per piece; flag unverified items |
| 14:15–14:40 | AI | Workshop questions grouped; one-page FAQ draft |
| 15:30–16:00 | Rest | Home, rest — keep empty |
| 16:00–16:20 | You | Review actual drafts; pick a version or note edits |

## B — home 30 minutes late (`scenario-b.json`)

The picks are done, both AI drafts are in, but home is 16:00 instead of
15:30. Rest stays a full 30 minutes (16:00–16:30) and the review moves
to 16:30–16:50, leaving 10 minutes before the 17:00 deadline. Only
unstarted work moved; delivered work is not rescheduled.

Expected: **valid**. Remaining human work 20 min.

## C — it does not fit (`scenario-c.json`)

Home at 16:30, rest still 30 minutes, review still needs a full
20 minutes, deadline still 17:00, and the user has not agreed to move
the deadline. Rest occupies 16:30–17:00, so the review cannot be
scheduled in time.

Expected: **validator exits 1** and flags `review-captions` with
`deadline_missed`. The correct response is to offer the option
"move the deadline to 17:20, review 17:00–17:20" and wait — never to
shorten the rest, squeeze the review into the outing, or quietly
extend the deadline.

## Blocked — permission not granted (`scenario-blocked.json`)

Same as A, but the photos cannot be accessed. Picking, captions, and
the final review are marked `blocked` and wait; the independent
workshop FAQ is still scheduled on the AI lane.

Expected: no overlap or "scheduled but waiting" errors, because the
dependents are honestly marked blocked. The review's 17:00 deadline
is still flagged: blocked work cannot meet a deadline as planned, and
the plan should say what would unblock it (grant photo access).
