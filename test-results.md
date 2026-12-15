# Test results

Owner: Mohammad Bashar Khan. Foundation run performed on 15 December 2026, macOS, Python 3.12, Flask 3.1.3.

Command: `python -m unittest -v` from the project directory.

Result: **8 tests passed**, 0 failures, 4.930 seconds.

Source fingerprint (SHA-256 over sorted source paths/content, requirements and tests): `2dbb73a68069437c61a38646ccb551c61abeed3556a1109abc174d85873724be`.

| Test | Actual result |
| --- | --- |
| Wrong password and anonymous access | Pass: failed login and redirects to login |
| CSRF and logout | Pass: missing token rejected and logout removes access |
| Duplicate and invalid signup | Pass: no invalid/duplicate users created |
| Role checks | Pass: own dashboard allowed; other role dashboards return 403 |
| Signup cannot create staff | Pass: supplied owner role ignored; password hashed |
| Staff CLI and repeated init | Pass: account created; existing users preserved |
| Invalid scoring inputs | Pass: bad ratings, weights and destination counts rejected |
| Worked scoring example and ties | Pass: expected top three and deterministic tie ordering |

These tests cover only the starter. There has been no manual browser or Windows setup test. Application ownership, document handling, payment, settings persistence, reviewer workflow and report release are not implemented or tested. Full FR-01 through FR-08 acceptance is still pending.

## Record future checks here

Requirement ID | commit | steps | expected | actual | Pass/Fail | evidence | retest result.

## PR #1 Owner integration verification — 15 December 2026

Tested the resolved Owner branch against main's Flask application and SQLite schema, using temporary databases and the Flask test client (Python 3.12). Commands:

- `python -m unittest -v`: 11 passed (8 foundation, 3 Owner integration).
- `python -m unittest discover -s tests -v`: 12 passed (Owner validation and worked examples).

New integration coverage: dashboard/payment form rendering, CSRF fields and rejection of missing tokens, Customer/Reviewer denial, payment reference/actor/time persistence, duplicate confirmation preserving the original reference, rejection of Draft payment, valid/invalid weight saves, empty configuration rejection and idempotent destination seeding.

The initial integration run exposed a syntax error introduced during conflict cleanup and a minimum-destination check placed too low in the validation helper. Both were corrected; both suites then passed. No full browser or end-to-end assessment test was performed. Customer and Reviewer workflows remain outside this verification. Bashar's 38 acceptance scenarios in docs/test-results.md remain Not Run.

## Reviewer/document integration verification

Executed against the updated jawad-backend working tree, Python 3.12 on macOS, with temporary databases and fictional uploads:

- python -m unittest -v: 19 passed (6.143 seconds).
- python -m unittest discover -s tests -v: 12 passed (0.006 seconds).
- Total: 31 passed, no failures.

Eight new integration tests cover the full submission/payment/assessment/release/report journey, document access and response headers, unpaid/wrong-role rejection, stale draft save/release rejection, stale settings, destination-bound reasons, invalid/incomplete assessment and CSRF, multiple applications and cross-customer isolation. The full journey checks report immutability, reviewer attribution and the expected score.

Test file: test_reviewer_workflow.py. Existing foundation/Owner tests also pass. This is automated Flask-client verification, not a manual browser, Windows or concurrent-thread stress test. Bashar's separate manual test plan still needs actual results recorded. Final SRS, research-source review and release sign-off are pending.
