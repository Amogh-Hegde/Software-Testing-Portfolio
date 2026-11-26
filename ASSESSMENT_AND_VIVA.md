# Assessment checklist and faculty demonstration — 20 marks

This guide maps the supplied assessment scheme to actual repository evidence. Marks are awarded by the faculty; completing these items does not guarantee a particular score.

## Criterion-by-criterion evidence
| Criterion | Marks | Evidence to open | What to explain / demonstrate |
|---|---:|---|---|
| GitHub repository creation and organization | 2 | README, folder tree, GitHub commit history | Application source, test documents, scripts, reports and screenshots are organized; commits show the actual work added. |
| Test plan and application understanding | 3 | 01_Test_Plan/Test_Plan.md; Application/app.py | Roles, scope, synthetic data, risk priorities, environment and exit criteria. Browser calls Python HTTP endpoints; SQLite stores records. |
| Test case design using testing techniques; automation/tool implementation | 5 | 02_Test_Case_Design/Test_Cases.csv and Test_Design.md; 05_Test_Automation/test_application.py | 43 application cases using EP, BVA, decision tables and state transitions; execute Python unittest automation. |
| Test execution and defect identification | 4 | 03_Test_Execution/Application_Retest.csv; 04_Defect_Reports/BUG-001.md; before/after logs | Actual application tests, expected versus observed behavior, one real resource-cleanup defect, fix and retest. |
| Documentation and README | 1 | README; RUN_AND_DEMO.md; test summary; 07_Screenshots/README.md; Conclusion.md | Team details, reproducible setup, evidence and limitations. |
| Demonstration and viva | 5 | Running application and this guide | Perform the workflow below and explain the choices in your own words. |

## Four main testing activities
1. **Test planning:** identify requirements, scope, risks, roles, environment and completion criteria.
2. **Test case design:** create 43 traceable application scenarios using four black-box techniques.
3. **Test execution:** run actual HTTP/SQLite tests, inspect results and capture selected real browser evidence.
4. **Defect identification and documentation:** review warning evidence, record BUG-001, correct connection cleanup and retest.

Additionally: prepare the execution summary and implement Python unittest automation. These are activities; EP/BVA/decision tables/state transitions are design techniques within activity 2.

## Explain the four design techniques
| Technique | Exact examples | Explain it simply |
|---|---|---|
| Equivalence partitioning | TC-001–005: valid, invalid, unknown, blank and inactive login; TC-023–026: valid and invalid statuses | Divide inputs into groups expected to behave similarly; test representative members. |
| Boundary value analysis | TC-012–015: ID lengths 0, 1, 20, 21; TC-030–034: 70%, 75%, 80%, 100%, 74.99% | Test around accepted limits; 74.99% must not become eligible through rounding. |
| Decision tables | TC-009/010/027 and design table: assignment, enrollment and valid input must all permit saving | Show combinations of conditions and the expected action. The table is a reduced rule table, not exhaustive combination coverage. |
| State transitions | TC-035–040: edit Draft; submit; lock; reject locked edit; Admin reopen; deny Faculty reopen | Test valid changes of state and forbidden transitions. |

## Rehearse before the demonstration
- Clone/open the repository, ensure Python 3 works and run the tests once.
- Use a fresh named database so duplicate records from an earlier demo do not interfere.
- Ensure the faculty can see GitHub and the browser. Keep the test summary and BUG-001 open in separate tabs.
- Assign each teammate one area to explain: plan, techniques, execution/automation, defects/results. Any member should still understand the whole workflow.

## 8–10 minute demonstration
### 1. Repository and plan (about 2 minutes)
Open https://github.com/Amogh-Hegde/Software-Testing-Portfolio. Show team details, folders and genuine commits. Open the test plan; explain Admin, Faculty and Student roles, unique attendance records and the 75% rule.

Say: “We built a local Student Attendance Management System, designed 43 test cases, executed them against the actual server and database, and retained evidence in GitHub.”

### 2. Application walkthrough (about 3 minutes)
From the repository root:
```sh
python3 Application/app.py --db Application/faculty-demo.sqlite3
```
Open http://127.0.0.1:8000. If that database already contains demo records, use a new database filename or an unused past date.

1. Sign in as **faculty01**, password **Demo123!**. Select S001, CSE101 and today; save Present. Show the Draft row and report (a fresh database gives 100%).
2. Save the same record again. Show duplicate rejection; explain this is expected behavior, not a defect.
3. Change to Absent and click Edit draft. Show the changed report.
4. Click Submit, then Lock. Attempt Edit draft: rejected. Explain state-transition testing.
5. Log out; log in as admin01 with the same password. Select the same student/course/date and Reopen. Explain why only Admin may reopen it.
6. Sign in as student01. Show own records and no editing controls. Request S002 in the report filter; show access denial.
7. If time permits, return to Faculty/Admin and download a filtered CSV report.

### 3. Techniques and automation (about 2 minutes)
Open the test case CSV and point to ID length boundaries, the 74.99% calculation case and the workflow cases. Run:
```sh
python3 -W always::ResourceWarning -m unittest discover -s 05_Test_Automation -p 'test_*.py' -v
```
Show the result: **51 test methods passed: 43 actual application HTTP tests + 8 separate reference-model tests**. Tests use isolated temporary SQLite databases and start the actual server on a free loopback port. The 10,000-session boundary fixture is inserted into test storage and checked through the real report API. This is automated integration testing at the HTTP/database level, not a Selenium browser suite.

### 4. Real defect and conclusion (about 2 minutes)
Open 04_Defect_Reports/BUG-001.md. Show ResourceWarning entries in the before log, the connection-close code change, and the after log showing all tests passed with no ResourceWarning. Explain that passing business-rule assertions did not catch improper resource cleanup; inspecting logs revealed it.

Show the screenshot index, retest register and summary. State the limitations: full manual/browser regression, load testing and production hardening remain outside the completed checks.

## Viva questions and short answers
**What is the application architecture?** HTML/JavaScript browser UI, Python standard-library HTTP server, SQLite persistence and cookie sessions. Role checks run on the server.

**Why use automation?** Repeatable regression checks run against fresh databases and can check precise calculation boundaries rapidly.

**Which tool did you implement?** Python unittest with urllib for actual HTTP requests and SQLite fixtures. The assignment says “such as” JUnit/Selenium/Postman, so we used unittest; ask the faculty whether a named tool is mandatory if local instructions differ.

**What is the difference between expected and actual results?** Expected comes from the requirement; actual is what was observed during execution. Test assertions compare them; logs and screenshots are evidence.

**What defect did you find?** SQLite connections were not explicitly closed. Python's SQLite context manager commits/rolls back a transaction but does not close its connection. We added explicit closing and verified the warnings disappeared in the regression run.

**Did it cause a crash?** No crash or exhaustion was observed. The observed evidence was unclosed-connection warnings. Resource exhaustion under extended use is a potential consequence, not a measured result.

**Why is duplicate rejection not a defect?** It is required validation. A defect would be accepting a duplicate or rejecting a valid distinct record.

**Why compare before rounding?** Display rounding can turn 74.99% into 75%; eligibility must follow the unrounded threshold.

**Why test authorization through HTTP?** Hidden buttons alone do not secure data; requests must also be rejected by the server.

**Why are some manual rows Not Run?** Automated API scenarios are complete; that does not mean every corresponding UI action was manually executed. Selected UI checks have screenshots; full manual coverage is recorded separately.

**Does 100% pass rate mean no defects?** No. It describes the executed assertions on this build. Resource warnings demonstrated a gap in the initial functional checks. Other untested behavior may still contain defects.

**What is your final result?** The 43 application scenarios and 8 reference tests pass after the cleanup fix; one confirmed resource-management defect is documented and retested. The application is suitable for this local academic demonstration, with the stated verification limits.
