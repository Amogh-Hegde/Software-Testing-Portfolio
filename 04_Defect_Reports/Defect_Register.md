# Defect register
Confirmed defects: **1 identified by log review on 26 November 2026; fixed and retested**. See [BUG-001: SQLite connection cleanup](BUG-001.md). All functional assertions in the original run passed, but its resource warnings were initially overlooked. The retest has 51 passing methods and no ResourceWarning output. No confirmed open defects remain from this investigation; untested behavior may still have defects.

## Copyable defect template
- ID / title:
- Related case / requirement:
- Reporter / date:
- Build / browser / OS / timezone:
- Severity / priority:
- Preconditions and synthetic data:
- Reproduction steps:
- Expected result:
- Actual result:
- Evidence path:
- Reproducibility:
- Assignee / status:
- Fix build / retest run / retest result:

Severity: Critical = system unavailable or major data loss; High = authorization failure or incorrect core result; Medium = partial functional failure; Low = cosmetic. Priority records repair urgency separately.

## Illustrative example — hypothetical, not an observed defect
- ID: EXAMPLE-001
- Title: Eligibility incorrectly granted after rounding 74.99% to 75%
- Requirement: R06; case: percentage 7499/10000
- Preconditions: aggregate fixture has 7499 Present of 10000 conducted sessions.
- Steps: open summary; inspect eligibility.
- Expected: not eligible because raw percentage is below 75%.
- Hypothetical actual: Eligible.
- Suggested severity/priority: High / P1.
- Status: Example only; do not count in metrics or submit as a real defect.
- Evidence: none; replace with observed evidence if reproduced.
