# Captured application screenshots

Captured on 25 November 2026 from the actual local application in the in-app browser. Application source: `1b73cec`. Data is synthetic. These are browser screenshots, not generated mockups. The login page displays intentionally published local demo credentials only.

Run: UI-SCREENSHOT-001. Environment: localhost:8000, isolated SQLite demo database, server-local date 2026-11-25. These focused UI checks supplement the 43 automated application tests; they do not mark all manual cases as executed.

## Login page

TC-001 setup; local synthetic demo accounts.

![Login page](01_login.jpg)

## Attendance saved

TC-009, TC-019, TC-023; S001 Present saved as Draft; report shows 100%.

![Attendance saved](02_attendance_saved.jpg)

## Duplicate attendance rejected

TC-022; second Save new rejected.

![Duplicate attendance rejected](03_duplicate_rejected.jpg)

## Locked record edit rejected

TC-036–TC-038; Submitted then Locked; edit rejected.

![Locked record edit rejected](04_locked_edit_rejected.jpg)

## Student view

Student01 sees S001 record and no attendance editing controls.

![Student view](05_student_view.jpg)

## Other student access denied

TC-011; student01 requests S002 and receives denial.

![Other student access denied](06_student_access_denied.jpg)
