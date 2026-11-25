# Execution guide
1. Confirm requirements and provision an isolated application, role accounts and synthetic data.
2. Record build, browser/OS, timezone, tester and execution timestamp in Execution_Register.csv.
3. Reset relevant data, perform each case's steps, and observe the persisted/server result as well as UI feedback.
4. Enter the observed Actual Result; set Pass, Fail, Blocked or Not Applicable. Give a reason for Blocked/Not Applicable. Never copy Expected Result without observing it.
5. Attach a redacted screenshot/log path. For Fail, create and link a defect ID.
6. Preserve RUN-001; append separate rows with a new run ID for retests, including the tested build.
7. Reconcile the summary using the latest applicable row per case for the chosen build/run.

All supplied manual rows are Not Run. Automation evidence is tracked separately.
