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
