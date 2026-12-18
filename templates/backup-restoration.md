# Backup restoration checklist

**Can somebody actually use the restored data?**

Fictional example. The club promised to recover within an hour and lose at most a day of changes. A test took 38 minutes. The newest record was 29 hours old. The time target passed, but the data loss target failed.

## Before the test

- [ ] Name the service, data owner, approved scope and test lead. ___
- [ ] Record the maximum recovery time and acceptable data loss. ___
- [ ] Confirm an isolated destination, authorized access and a cleanup plan. ___
- [ ] Record the backup reference, restore point and simulated outage time in UTC. ___

Stop if the restore could overwrite live data or send real notifications.

## Record the outcome

- [ ] Start time and time the service became usable in UTC: ___
- [ ] Elapsed time compared with the recovery target: ___
- [ ] Newest recovered record compared with the simulated outage time: ___
- [ ] Confirm sample records, permissions and a normal user task. Evidence: ___
- [ ] Record what you did not test. ___
- [ ] Remove test copies according to the approved plan and confirm cleanup. ___

**Decision** (pass, fail or incomplete): ___

Owner, corrective action, retest date and result: ___
