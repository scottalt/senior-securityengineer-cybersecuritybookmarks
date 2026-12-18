# What would you do?

[All bookmarks](../README.md) · [Engineering templates](../TEMPLATES.md)

These ten situations are fictional. Open any question to see what I’d check and what might change my mind.

<details>
<summary>1. You have 2,400 findings and one maintenance window. What gets fixed tonight?</summary>

The highest score belongs to a test server. A lower score belongs to the customer portal, and the vendor says people are actively exploiting that issue.

I’d start with the portal. Confirm the affected version and feature are in use, whether customers can reach that feature and what a compromise would mean for their data. If the feature is disabled and the test server has access to production, the order could change.

If there are signs someone already got in, escalate through incident response immediately. After the change, verify the running version on every affected instance and assign someone to follow up on any that missed it.

[Patch decisions](../PATCHING.md) · [Prioritization worksheet](../templates/vulnerability-prioritization.csv)

</details>

<details>
<summary>2. A supplier emails new bank details. The message passed every email check. Do you pay?</summary>

Hold the change. Call the supplier using a number already on file and follow the usual payment approval process. A compromised mailbox can send authenticated email. Replying to the same conversation could put you straight back in touch with the person who changed the details.

[What email authentication proves](../EMAIL.md)

</details>

<details>
<summary>3. Someone moved from payroll to sales. Their old manager says to leave access alone for a bit. Is that enough?</summary>

Which payroll task is still theirs, and until when? A handover might justify read access to one report for a week. It’s hard to see why they’d still need to change anyone’s pay. Have the owner approve the specific access and check what the person can still do through group memberships when it expires.

[Identity and access](../IDENTITY.md) · [Access review workbook](../templates/access-review.xlsx)

</details>

<details>
<summary>4. The engineer who built the monthly billing export left on Friday. It’s Tuesday and nothing has broken. Can you close the handoff?</summary>

Has the export even run yet? Keep the normal offboarding process moving. Find out which identity runs the job, who receives failures and who can verify the next file against the billing records. Give that person the date of the next run.

[Application ownership register](../templates/application-ownership.csv)

</details>

<details>
<summary>5. A cloud storage review flags a folder shared with another company. Do you remove access?</summary>

It could be the courier collecting today’s shipping labels. Check the recipient account, the agreement and exactly which files it can read. If the courier also has access to the customer archive, involve the data owner and incident team right away. Ask whether a narrower permission would let the courier collect the labels safely.

[Cloud permissions and inherited access](../CLOUD.md)

</details>

<details>
<summary>6. The team wants a 30-day exception while it replaces an old system. What happens on day 31?</summary>

I’d ask that before anyone signs. Who can accept the risk, what limits it for those 30 days, and who checks that the replacement actually took over? If the project slips, the owner needs to bring the remaining risk back for a decision before expiry. A calendar reminder won’t switch the old system off.

[Security exception register](../templates/security-exceptions.csv)

</details>

<details>
<summary>7. Your AI-built app hides private expenses from friends. Is it ready to share?</summary>

Keep it private until you can explain where the app checks who owns each record. With two test accounts and made-up expenses, check what each person sees in the app and in the downloadable statement. It’s easy to remember the screen you’ve been staring at for a week and forget the export.

[AI and vibe coding](../AI.md) · [Security design review](../templates/security-design-review.md)

</details>

<details>
<summary>8. The alert queue dropped by 80% after a rule change. Did you improve it?</summary>

Check whether the rule ran and whether yesterday’s events arrived. Then compare the old and new results against the same records, including a case an analyst confirmed mattered. If that case disappeared too, reopen the change before calling it a win.

[Detection quality and rule health](../DETECTION.md)

</details>

<details>
<summary>9. A customer reported a problem at noon. The earliest record you’ve found is from 9 a.m. When did the incident start?</summary>

You don’t know yet. Record the time zone, when the event occurred and when someone reported it. The earliest event you’ve found might be the first one you still have logs for. Tell the next person which period is missing and who’s checking another source.

[Incident response](../RESPONSE.md) · [Incident timeline](../templates/incident-timeline.csv)

</details>

<details>
<summary>10. The restore completed in 20 minutes. Can the shop start taking orders again?</summary>

What if that backup was six hours old? Ask the order team to reconcile recent payments with restored orders before reopening. A customer who already paid shouldn’t have to place the same order twice.

[Backup restoration checklist](../templates/backup-restoration.md)

</details>
