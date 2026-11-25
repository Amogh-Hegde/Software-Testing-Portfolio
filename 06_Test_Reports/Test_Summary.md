# Actual application test summary
Date: 25 November 2026. Source fingerprint (SHA-256 prefix of app.py + index.html): `2a0c2931e5e8`.
Environment: Python 3.13.3; Darwin 27.2.0; localhost HTTP; temporary SQLite per test.

| Suite | Executed | Passed | Failed | Errors |
|---|---:|---:|---:|---:|
| Actual application HTTP/SQLite tests | 43 | 43 | 0 | 0 |
| Separate reference-model unit tests | 8 | 8 | 0 | 0 |
| Total automated test methods | 51 | 51 | 0 | 0 |

[Captured raw output](Automation_Output.txt) records the successful run. [Application execution register](../03_Test_Execution/Application_Execution.csv) maps each actual application test to the planned case. The 43-test application suite pass rate is 100% for the executed API scenarios.

Browser smoke checks: loaded login page, signed in as faculty01, saved Present attendance for S001/CSE101 on 2026-11-25, observed a persisted Draft row and 100.00%/Eligible overview. These limited browser observations do not constitute full manual execution of every case. The original manual Execution_Register.csv remains Not Run.

No confirmed application defects were observed in this run. The rounding example is hypothetical and excluded from totals. The initial sandbox-restricted attempt could not bind a local socket; after localhost permission was granted, the unchanged suite completed with 51 passes. This was an environment issue, not an application defect.

Coverage includes login, active accounts, role/record access, student input boundaries, dates, duplicate/status/enrollment validation, calculation boundaries, workflow transitions, report filters, CSV reconciliation and logout invalidation. Create-course and enrollment UI flows, broad browser compatibility, accessibility, load testing and security auditing need further coverage. Passing tests support the covered local demo behavior; they do not establish production readiness or satisfy all manual exit criteria.

## Additional browser evidence
UI-SCREENSHOT-001 on 25 November 2026 verified faculty login, attendance save, duplicate rejection, submission/locking, locked-edit rejection, student own-record display and cross-student denial. See [six captured screenshots](../07_Screenshots/README.md). These checks supplement the prior automated results; no automated suite was rerun for this documentation-only update.
