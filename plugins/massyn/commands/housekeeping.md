---
description: Sync the current repo, investigate every CI failure, PR, alert, issue and layout problem, then fix it all on one branch and PR once approved
---

Load the `massyn:devops` skill, then run the housekeeping job in its `references/housekeeping.md`
on the current repo only.

The goal is a repo with nothing outstanding. Investigate every failure to its root cause, do not just
list it. The check is read-only. Give the report, end with the fix bundle and a single "Shall I fix it
all?", then stop and wait. A yes fixes everything on one working branch and one PR. Do not comment,
label, close, trigger a deploy, approve or merge anything without the user's explicit yes for that
specific action.
