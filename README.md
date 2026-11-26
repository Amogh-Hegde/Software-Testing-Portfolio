# Software Testing Portfolio
## Student details
| Student name | USN |
|---|---|
| Amogh Hedde | 1MS23IS012 |
| Chetan Raj | 1MS23IS033 |
| Akash Raghu | 1MS23IS002 |
| Girik Gangwani | 1MS23IS066 |

- Semester: VII
- Section: A
- Institution: Ramaiah Institute of Technology
- Faculty: Kavya KS
- Subject: Software Testing
- Application: Student Attendance Management System
- Local application URL: http://127.0.0.1:8000
- Tested source: commit `1b73cec` (application source unchanged by this documentation update)
- Repository: https://github.com/Amogh-Hegde/Software-Testing-Portfolio

## Objectives
Plan testing, apply black-box design techniques, execute repeatable tests, record defects with evidence, and demonstrate automation through meaningful GitHub activity.

## Project description
The selected system manages students, courses, attendance entries, attendance percentages and reports. This portfolio assumes Admin, Faculty and Student roles. Requirements below are proposed test requirements; confirm them with the actual application before execution.

## Deliverables
| Folder | Contents |
|---|---|
| [01_Test_Plan](01_Test_Plan/Test_Plan.md) | Scope, assumptions, risks and criteria |
| [02_Test_Case_Design](02_Test_Case_Design/Test_Design.md) | EP, BVA, decision tables, state transitions and CSV cases |
| [03_Test_Execution](03_Test_Execution/) | Execution and retest registers |
| [04_Defect_Reports](04_Defect_Reports/Defect_Register.md) | Defect template and illustrative example |
| [05_Test_Automation](05_Test_Automation/README.md) | Executable Python unittest reference model |
| [06_Test_Reports](06_Test_Reports/Test_Summary.md) | Manual status and automation evidence |
| [07_Screenshots](07_Screenshots/README.md) | Captured application screenshots and evidence index |

Run automation with `python3 -m unittest discover -s 05_Test_Automation -p 'test_*.py' -v`.

## Application and verified results
The working local Python/SQLite application is included in [Application](Application/). No third-party packages are needed.

On 25 November 2026, 43 actual application HTTP tests and 8 reference-model unit tests passed. See [test summary](06_Test_Reports/Test_Summary.md). Browser smoke checks verified faculty login and saving attendance. Full manual UI execution remains separate; original manual rows are still Not Run. A subsequent review identified and fixed BUG-001 (unclosed database connections); the warning-enabled retest passed all 51 methods. See [BUG-001](04_Defect_Reports/BUG-001.md). EXAMPLE-001 remains hypothetical.

## Application screenshots
See [captured browser evidence](07_Screenshots/README.md) for six screenshots and their case references.

![Attendance saved](07_Screenshots/02_attendance_saved.jpg)
