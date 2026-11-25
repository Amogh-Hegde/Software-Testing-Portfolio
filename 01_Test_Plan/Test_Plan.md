# Test plan — Student Attendance Management System
## Proposed requirements (confirm before execution)
| ID | Requirement |
|---|---|
| R01 | Active users authenticate with correct credentials; inactive users cannot log in. |
| R02 | Admin manages students and courses; Faculty marks assigned courses; Students view only their own records. |
| R03 | Student IDs are unique, required and 1–20 characters; names are required. |
| R04 | A student/course/date combination has one attendance record; dates must be valid and not in the future. |
| R05 | Attendance is Present or Absent; only enrolled students can be marked. |
| R06 | Percentage = present / conducted sessions × 100. Zero sessions displays N/A. Eligibility uses the unrounded value with threshold >= 75%. |
| R07 | Draft attendance can be submitted, then locked; only Admin can reopen a locked record. |
| R08 | Reports respect course/date filters, reconcile with records and export matching data. |
| R09 | Logout invalidates the session; server-side authorization protects direct URLs and requests. |

## Scope and approach
Test login, authorization, student validation, attendance entry, calculations, workflow and reports. Use equivalence partitioning (EP), boundary value analysis (BVA), decision tables (DT), state transitions (ST), negative and functional testing. Automated reference-model unit testing is the additional activity. Production performance, full penetration testing and integrations are outside scope.

## Environment and data
Record URL, version/source commit, browser/OS, timezone and test date in each execution run. Use an isolated test database and synthetic accounts: admin01, faculty01 (assigned CSE101), faculty02 (unassigned), student01 (S001), inactive01. Provision credentials privately. Seed S001/S002 enrolled in CSE101 and S003 not enrolled. Use institution-local dates; freeze a reference date for reproducible future-date tests. Restore data after each case that changes it.

## Entry criteria
Confirmed requirements; accessible stable build; role accounts available; synthetic data seeded; permission to test granted; known issues recorded.

## Execution and defect handling
Tester executes each case and attaches actual observations and evidence. A reviewer reproduces defects, assigns severity/priority, and links cases. Retest fixes on the new build and run relevant regression cases. Defect workflow: New → Triaged → Assigned → Fixed → Retest → Closed; failed retest → Reopened.

## Exit criteria
All planned cases executed or exclusions justified; no open Critical/High defects; fixes retested; core regression passes; report reconciled with execution register. Faculty/team approval required for accepted remaining risks.

## Risks and responsibilities
Incorrect percentages can affect eligibility (High); authorization leaks student data (High); duplicate entries distort reports (High). Prioritize R02, R04, R06 and R09. Test lead confirms scope and summarizes results; tester executes and captures evidence; reviewer checks defects and traceability. Record actual owners and dates before testing.

## Schedule
Day 1: confirm requirements/environment and plan. Day 2: review design/data. Day 3: execute and log defects. Day 4: automate, retest and summarize. Day 5: review GitHub evidence and demonstrate. Replace with actual dates.

## Implemented application
Application/app.py and Application/index.html implement these proposed requirements for a local academic demo. A session is one student/course/date record. Dates use server-local time. Reports include every saved record regardless of workflow state. Actual API execution is in APP-RUN-001; full manual UI exit criteria remain pending.
