# Test design and traceability
Authoritative detailed cases are in [Test_Cases.csv](Test_Cases.csv). Review proposed requirements against the real application first.

## Equivalence partitioning
Login: active valid, active invalid, nonexistent, inactive, blank. Student IDs: empty, valid length, overlength, duplicate. Dates: valid past/today, future, invalid calendar value. Status: Present/Absent (valid), other/empty (invalid).

## Boundary value analysis
ID limits: 0, 1, 20, 21 characters. Attendance dates: yesterday, today, tomorrow. Eligibility: 70%, 75%, 80%, plus 74.99% to catch premature rounding; 0%, 100% and zero denominator are included.

## Decision table: marking attendance
| Rule | Authenticated faculty | Assigned course | Student enrolled | Valid unique date/status | Allow save |
|---|---|---|---|---|---|
| D1 | Yes | Yes | Yes | Yes | Yes |
| D2 | No | — | — | — | No |
| D3 | Yes | No | — | — | No |
| D4 | Yes | Yes | No | — | No |
| D5 | Yes | Yes | Yes | No | No |

D2 is covered by the logout request test. Other rule conditions are covered by assignment, enrollment and invalid/duplicate entry cases. A dash means irrelevant once an earlier mandatory condition fails.

## State transitions
Draft --edit--> Draft --submit--> Submitted --lock--> Locked --Admin reopen--> Draft.
Faculty edit/reopen from Locked must be denied. Confirm the actual application's workflow; adapt or mark cases Not Applicable with a reason if locking does not exist.

## Traceability
Each CSV row includes a requirement ID and technique. Every R01–R09 has cases. Use the same case ID in execution, defects, screenshots and final summary.
