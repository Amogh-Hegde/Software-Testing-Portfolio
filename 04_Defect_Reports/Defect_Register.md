# Defect register
Confirmed application defects: **0 observed in the 43-test application run on 25 November 2026**. All covered API scenarios passed. This does not prove absence of defects; see the test summary for coverage limits.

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
