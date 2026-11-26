# Run and demonstrate the tested attendance application

## 1. Open the project
Extract Software-Testing-Portfolio.zip. Open a terminal inside the extracted Software-Testing-Portfolio folder. Install Python 3 if it is unavailable. No pip or npm dependencies are needed.

## 2. Start the application
```sh
python3 Application/app.py
```
Open http://127.0.0.1:8000 in a browser. Stop the server with Ctrl+C. If port 8000 is busy, use `python3 Application/app.py --port 8001` and open port 8001 instead.

The database is created automatically at Application/attendance.sqlite3. It persists across restarts. For a fresh isolated demonstration without deleting previous records, use `python3 Application/app.py --db Application/fresh-demo.sqlite3`.

## 3. Demo accounts
All supplied accounts use password **Demo123!**. These are synthetic local demo credentials.

| Username | Role | Access |
|---|---|---|
| admin01 | Admin | Create students/courses, enroll, manage attendance and reopen locked records |
| faculty01 | Faculty | Mark and report on assigned CSE101 |
| faculty02 | Faculty | Mark and report on assigned CSE102 |
| student01 | Student | View own S001 attendance |
| inactive01 | Inactive | Login must be rejected |

Seed data: S001 and S002 enrolled in CSE101; S003 enrolled in CSE102. New students must be enrolled using the Admin controls before attendance can be saved.

## 4. Faculty demonstration (8–10 minutes)
1. Show README, the test plan and test design CSV in GitHub.
2. Sign in as faculty01. Choose S001, CSE101 and today; leave Present selected. Click **Save new**. Show the saved Draft row and 100% attendance.
3. Click **Save new** again. Show duplicate rejection. Choose Absent and click **Edit draft**. Show 0% attendance.
4. Click **Submit**, then **Lock**. Try **Edit draft** again: it must be rejected.
5. Log out. Sign in as admin01; select the same record and click **Reopen**. Show Draft state. Optionally create a student, enroll it and record attendance.
6. Log in as student01. Show its own report and the absence of attendance editing controls. Filter by S002 to demonstrate server-side denial.
7. Return to Faculty/Admin; select report dates and click **Download CSV**. Compare exported rows with the report.
8. Run the test command below. Show real output, execution records and the summary. Explain EP, BVA, decision tables and state transitions using the design document.
9. Explain limitations: this is a local academic demo, not a production deployment; broad browser testing and performance/security audits are not completed.

To repeat the entry demo with an existing database, use another past date with no record or a fresh database path. Report filters are separate from the attendance-entry course selection.

## 5. Run the actual tests
From the repository root:
```sh
python3 -m unittest discover -s 05_Test_Automation -p 'test_*.py' -v
```
Expected result: **51 test methods pass** (43 real application HTTP/SQLite tests + 8 reference-model unit tests). Each application test creates a fresh temporary database and starts the real server on a free local port. No running demo server is required. Loopback networking must be permitted.

The report calculation tests seed precise records in the isolated database, then check the real HTTP report response. The 74.99% case uses 10,000 synthetic sessions. Dates follow the server's local timezone; set your computer timezone to Asia/Kolkata for the intended college demo.

## 6. Complete the submission
Fill student names, roll numbers, institution and faculty in README. Capture your own screenshots of the running app and terminal. Create a GitHub repository named Software-Testing-Portfolio, upload this complete folder, and follow the commit instructions in README. Do not upload SQLite databases, private student information or actual credentials.

## Implementation map
- Application/app.py: HTTP server, SQLite persistence, password hashing, session cookies, role authorization and report calculations.
- Application/index.html: responsive browser interface and API client.
- 05_Test_Automation/test_application.py: 43 application tests mapped to TC-001–TC-043.
- 06_Test_Reports/Automation_Output.txt: captured execution output.
- 03_Test_Execution/Application_Execution.csv: automated scenario results; UI-specific manual steps remain separately tracked.

Known limits: no self-service account/password management, no session expiry beyond logout/server restart, no production TLS/rate limiting, no bulk attendance import, and no full browser regression suite. The server binds only to 127.0.0.1. Reports count saved records in Draft, Submitted and Locked states; locking controls editing, not report inclusion. Each student/course/date represents one conducted session, so multiple sessions on one day are outside this model.

For assessment preparation and the real defect/fix/retest walkthrough, use [ASSESSMENT_AND_VIVA.md](ASSESSMENT_AND_VIVA.md). Current defect status and retest evidence are in BUG-001 and APP-RUN-002; the initial statement of no observed defects has been superseded by log review.
