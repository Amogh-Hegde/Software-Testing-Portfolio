# Automated testing
Run from the repository root:
```sh
python3 -m unittest discover -s 05_Test_Automation -p 'test_*.py' -v
```
Python standard library only. `test_application.py` starts the actual Application/app.py HTTP server with a temporary SQLite database for each of 43 tests. Test names map directly to TC-001–TC-043. Assertions cover response status and, where relevant, persisted records, workflow states, percentages, export rows and session invalidation. Precision fixtures are inserted directly into each test database and verified through the actual report endpoint.

`test_attendance.py` supplies 8 separate reference-model tests retained from the initial portfolio. Those 8 do not test the application; the 43 application tests do. Application HTTP tests cover API equivalents of the planned cases; they do not substitute for UI-specific checks or screenshot capture. Cases involving direct URL authorization use the protected API route.

See ../06_Test_Reports/Automation_Output.txt for captured output and ../03_Test_Execution/Application_Execution.csv for traceability.
