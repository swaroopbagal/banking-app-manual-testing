# QA Demo Bank — Manual Testing + Python Smoke Automation

A downloadable QA portfolio project containing a local demo banking web application, manual testing documentation, test cases, traceability, defect reporting and automated smoke tests.

## Contents
- app.py — runnable local demo banking application.
- tests/test_app.py — pytest smoke tests.
- test-cases/test-cases.csv — 15 manual test cases.
- docs/test-plan.md — scope, approach, environment and risks.
- docs/test-scenarios.md — scenarios and test design techniques.
- docs/rtm.md — requirements traceability matrix.
- docs/defect-report-template.md — reusable defect template.
- reports/ — execution and summary report templates.
- screenshots/ — instructions for adding genuine evidence.

## Requirements
Python 3.10 or newer, pip and a modern browser.

## Setup and run
1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Create a virtual environment: python -m venv .venv
4. Activate it:
   - Windows PowerShell: .venv\Scripts\Activate.ps1
   - macOS/Linux: source .venv/bin/activate
5. Install dependencies: pip install -r requirements.txt
6. Start the app: python app.py
7. Open http://127.0.0.1:5000

## Demo credentials
Username: testuser
Password: Password123!

## Run automated tests
With the virtual environment active, run: pytest

Eight automated smoke tests are included. Run them locally and record the actual result; the expected test count is not evidence until execution is performed.

## Manual QA workflow
1. Read the test plan and scenarios.
2. Execute the CSV test cases.
3. Record actual results and attach genuine evidence.
4. Log defects using the defect template.
5. Update the RTM, execution report and summary report.
6. Add genuine screenshots following screenshots/README.md.

## Features
Login/logout, protected dashboard, beneficiary creation and duplicate checks, transfer validation, balance deduction and transaction history.

## Safety and limitations
This is an educational mock application, not a real banking product. It has no database, external payment integration, OTP or production-grade security. Data is stored in memory and resets when the server restarts. Use only local practice; never deploy publicly or enter real credentials, account numbers or customer information.

## Author
Swaroop Bagal · MCA Graduate · C-DAC Certified
GitHub: https://github.com/swaroopbagal
LinkedIn: https://www.linkedin.com/in/swaroop-bagal/
Email: swaroopbagal06@gmail.com

## Continuous integration
GitHub Actions runs the pytest smoke suite on pushes and pull requests to main. Check the Actions tab for the latest run result.
