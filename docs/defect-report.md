# Defect Reporting

## Defect report template
| Field | Details to record |
|---|---|
| Defect ID | Unique ID from Jira or defect tracker |
| Summary | Short, specific title |
| Environment | Build, browser, OS, test environment |
| Preconditions | Required state and data |
| Steps to reproduce | Numbered, repeatable steps |
| Expected result | Behavior required by specification |
| Actual result | Behavior observed |
| Severity / Priority | Impact / urgency |
| Evidence | Screenshot, recording, logs; mask sensitive data |
| Status | New, Open, In Progress, Fixed, Retest, Closed, Reopened |

## Illustrative practice defect (not a verified live defect)

**BUG-SAMPLE-001 – Transfer form accepts a zero amount**
- Module: Fund Transfer
- Preconditions: User is logged in and a dummy beneficiary exists.
- Steps: Open Fund Transfer; select beneficiary; enter 0; submit.
- Expected: Zero amount is rejected and no transaction is created.
- Illustrative actual: Form proceeds without the expected validation.
- Suggested severity/priority: High / High (confirm with project team).
- Status: Example only; not filed in a live tracker.

## Good practices
- Report one issue per defect.
- Include exact steps, environment, expected and actual results.
- Attach evidence where possible; mask credentials, account numbers, and personal data.
- If an issue cannot be reproduced, record time, environment, available logs, and attempts. Do not invent evidence.
- Retest the fix and run relevant regression tests.
