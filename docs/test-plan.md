# Test Plan — QA Demo Bank

## Objective
Validate authentication, dashboard, beneficiary management, fund transfer, transaction history and logout for a fictional banking web application.

## Scope
In scope: positive and negative functional checks, required-field validation, account-number format, amount boundaries, access control and logout.
Out of scope: real payment rails, bank integrations, production security certification, load testing, OTP delivery and external APIs.

## Approach
1. Review sample requirements and identify risks.
2. Design positive, negative, boundary and basic security scenarios.
3. Execute the manual CSV test cases in a local browser.
4. Run automated smoke checks with pytest.
5. Record actual results, defects and genuine evidence.
6. Retest fixes and perform regression checks.

## Environment
Python 3.10+, Flask and pytest from requirements.txt, modern browser, local URL http://127.0.0.1:5000.
Demo user: testuser. Demo password: Password123!

## Entry criteria
Application starts locally, test data is reset, test cases and expected results are reviewed.

## Exit criteria
All planned cases have an execution status; critical/high defects are fixed or accepted; evidence is attached; summary report is updated.

## Risks and assumptions
Educational mock only. Data is stored in memory and resets when the server restarts. This app is not secure or suitable for real banking use. Never use real customer or financial data.

## Deliverables
Test plan, scenarios, CSV test cases, RTM, defect template, execution log, summary report, automated tests and evidence folder.
