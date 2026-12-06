# Banking Application – Test Scenarios

| Scenario ID | Module | Scenario | Priority |
|---|---|---|---|
| TS-LOGIN-01 | Login | Login with valid credentials | High |
| TS-LOGIN-02 | Login | Reject invalid username/password | High |
| TS-LOGIN-03 | Login | Validate blank required fields | High |
| TS-LOGIN-04 | Login | Verify password masking | Medium |
| TS-LOGIN-05 | Login | Verify logout ends session | High |
| TS-DASH-01 | Dashboard | Display signed-in user's accounts | High |
| TS-DASH-02 | Dashboard | Verify balance format and currency | Medium |
| TS-BEN-01 | Beneficiary | Add beneficiary with valid details | High |
| TS-BEN-02 | Beneficiary | Validate mandatory/invalid fields | High |
| TS-BEN-03 | Beneficiary | Check duplicate beneficiary handling | Medium |
| TS-TRF-01 | Transfer | Transfer valid amount to active beneficiary | Critical |
| TS-TRF-02 | Transfer | Prevent transfer above available balance | Critical |
| TS-TRF-03 | Transfer | Reject zero, negative, blank, malformed amounts | High |
| TS-TRF-04 | Transfer | Verify review details before confirmation | High |
| TS-TRF-05 | Transfer | Verify reference and balance after success | Critical |
| TS-HIST-01 | History | Show completed transfer in history | High |
| TS-HIST-02 | History | Filter transactions by date | Medium |
| TS-SESSION-01 | Session | Verify inactivity timeout | High |

Detailed steps and expected results are in [test-cases.csv](../test-cases/test-cases.csv).

**Note:** Exact transfer limits, fees, lockout rules, and timeout values must come from approved requirements; do not assume them.
