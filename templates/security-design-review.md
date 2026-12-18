# Security design review

**What can the wrong person see or change if this ships?**

Fictional example. A club calendar lets guests read public events. The invite list includes private email addresses. Hold the release until a test with made-up invitations confirms only organizers can read that list, including in exports.

## Scope

- Change, owner and review date: ___
- People, services and permissions involved: ___
- What data moves where, who controls each handoff and when copies expire: ___
- What stays outside this review: ___

## Check one risk per row

| What could go wrong? | What prevents it? | How will we verify it safely? | Evidence | Owner and due date |
| --- | --- | --- | --- | --- |
| ___ | ___ | ___ | ___ | ___ |

## Release decision

- What will we log and who will notice if the control fails? ___
- When would we roll back and who can do it? ___
- Open risks, authorized approver and decision record: ___
- Decision (hold, approve or approve with conditions), reviewer and date: ___
- Conditions to recheck before release: ___
