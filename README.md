# Banking Application | Manual QA Case Study

A structured manual testing portfolio case study for a sample online banking application. The documentation demonstrates how a QA tester can organise requirements, derive test scenarios, write detailed test cases, track execution and document defects.

<p>
<img src="https://img.shields.io/badge/Project-Manual%20QA-34495E" alt="Manual QA"/>
<img src="https://img.shields.io/badge/Documentation-Test%20Design-2D9CDB" alt="Test design"/>
<img src="https://img.shields.io/badge/Traceability-RTM-6C5CE7" alt="RTM"/>
<img src="https://img.shields.io/badge/Defect-Reporting-D97706" alt="Defect reporting"/>
</p>

## Project scope

| Module | Testing focus |
|---|---|
| Login and logout | Authentication, validation and session end |
| Dashboard | Account summary and balance display |
| Beneficiary management | Required fields, input format and duplicate handling |
| Fund transfer | Amount validation, review, confirmation and balance update |
| Transaction history | Transaction visibility and date filtering |
| Session management | Inactivity timeout and protected-page access |

## Documentation included

| Document | Purpose |
|---|---|
| [Test scenarios](docs/test-scenarios.md) | High-level module and feature coverage |
| [Detailed test cases](test-cases/test-cases.csv) | Preconditions, steps, data, expected results and priority |
| [Defect report guide](docs/defect-report.md) | Defect fields, reproduction guidance and an illustrative example |
| [Requirements Traceability Matrix](docs/rtm.md) | Links sample requirements to test cases |
| [Test execution report](reports/test-execution-report.md) | Records actual outcomes and evidence |
| [Test summary report](reports/test-summary-report.md) | Summarises scope, risks and exit assessment |

## QA approach

1. Review the stated requirement and identify testable conditions.
2. Create positive, negative, boundary and security-related scenarios.
3. Write test cases with clear preconditions, steps, test data and expected results.
4. Execute against an authorised test environment.
5. Record actual results and attach evidence.
6. Log reproducible defects with expected versus actual behaviour.
7. Retest fixes and perform relevant regression checks.

## Defect reporting standard

Each defect should include a concise summary, environment, preconditions, reproducible steps, expected result, actual result, severity, priority and supporting evidence. Sensitive values must be masked.

## Project status and data safety

This repository is a **documentation-based practice case study**; no live banking application has been tested. Test cases are intentionally marked **Not Run** until execution is performed in an authorised demo environment. The sample defect is clearly labelled illustrative and is not a verified live defect.

Use synthetic test data only. Never use real banking credentials, account numbers or customer information.

## Author

**Swaroop Bagal** · MCA Graduate · C-DAC Certified  
[GitHub](https://github.com/swaroopbagal) · [LinkedIn](https://www.linkedin.com/in/swaroop-bagal/) · [Email](mailto:swaroopbagal06@gmail.com)
