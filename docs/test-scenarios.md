# Test Scenarios

| Scenario ID | Module | High-level scenario |
|---|---|---|
| TS-01 | Login | Verify valid, invalid and blank credentials |
| TS-02 | Dashboard | Verify authenticated dashboard and balance |
| TS-03 | Access control | Verify protected pages redirect unauthenticated users |
| TS-04 | Beneficiary | Add beneficiary with valid and invalid account details |
| TS-05 | Beneficiary | Verify duplicate beneficiary handling |
| TS-06 | Fund transfer | Verify successful transfer and balance deduction |
| TS-07 | Fund transfer | Verify zero, negative, malformed and over-balance amounts |
| TS-08 | Transaction history | Verify successful transfers appear in history |
| TS-09 | Session | Verify logout and post-logout protected-page access |

## Test design techniques
- Equivalence partitioning: valid versus invalid inputs.
- Boundary value analysis: zero, minimum positive amount and over-balance amount.
- Negative testing: blank, malformed and duplicate inputs.
- State transition testing: logged out → logged in → logged out.
