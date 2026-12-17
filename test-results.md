# Test results

Maintainer: Mohammad Bashar Khan. Updated 17 December 2026.
This is the main results record. The separate [manual test plan](docs/test-results.md) retains its individual scenarios; this summary does not mark every scenario passed.

## Latest automated run

Code version: `f7497b0` (before this documentation update). macOS, project Python 3.12 virtual environment. Rerun by the coding assistant on 17 December 2026 using temporary test databases.

| Command | Actual result |
| --- | --- |
| `python -m unittest -v` | 19 passed, 0 failures (3.409 seconds) |
| `python -m unittest discover -s tests -v` | 12 passed, 0 failures (0.001 seconds) |
| Total | **31 passed** |

Coverage includes login/roles/CSRF, Owner payment/settings, scoring, protected documents, multiple applications and customer isolation, unpaid review rejection, draft saving, stale-page rejection, report release and locked reports. Test files: test_foundation.py, test_owner_integration.py, test_reviewer_workflow.py and tests/test_owner_rules.py.

## Hosted availability checks — 17 December 2026

Live site: https://jawadxd.pythonanywhere.com/login. Hosting is complete. Checks below were performed by the coding assistant with ordinary unauthenticated HTTP requests; the deployed Git commit was not exposed by the site.

| Check | Actual result | Status |
| --- | --- | --- |
| HTTP entry URL | Redirected to HTTPS and reached the login page | Pass |
| HTTPS login and signup pages | Both returned HTTP 200 | Pass |
| /static/style.css | Returned HTTP 200 with the portal stylesheet | Pass |
| Session cookie attributes | Secure, HttpOnly and SameSite=Lax present | Pass |
| Logged-out /customer/, /owner/ and /reviewer/ | Each redirected to login | Pass |
| Logged-out /documents/1 | Redirected to login; no evidence returned | Pass |

Jawad also supplied successful console output for a fresh PythonAnywhere clone, Python 3.12 virtual environment, requirements installation, database initialization, destination seeding and Owner/Reviewer account creation. This confirms setup steps, not an authenticated hosted assessment journey. No hosted data was changed during these public checks. Full logged-in workflow and data persistence after Web-tab reload remain unrecorded.

## Manual workflow — reported by Jawad

Date: 16 December 2026. Environment: local browser at http://127.0.0.1:5001. Application #1. Evidence: page text and outcomes shared by Jawad in the project chat; no screenshots are stored in this repository. The exact running commit was not captured during the walkthrough.

| Step | Expected | Actual result | Status |
| --- | --- | --- | --- |
| Customer saves and submits an application | Draft becomes Submitted; payment Pending | Dashboard and submission page showed these values | Pass |
| Owner confirms simulated payment | Confirmation reference and time saved | Confirmed, reference demo-001 displayed | Pass |
| Reviewer logs in and opens evidence | Paid application and PDF accessible | Assessment page opened and PDF loaded | Pass |
| Reviewer saves sample ratings 4, 3, 5 | New Zealand 82, Canada 80, Australia 78 | All three results matched | Pass |
| Reviewer saves reasons and releases | Approved report becomes visible to Customer | Customer report showed reasons, reviewer and approval time | Pass |
| Customer views released report | Three recommendations and demonstration disclaimer | Report displayed all required information | Pass |

The uploaded UML study PDF tested file handling only. It did not verify education, experience or language. Sample ratings were used for the scoring test; no migration research was consulted. Approval time displayed: `2026-12-16T05:27:14+00:00`.

## Remaining checks

- Manual creation of a second application and a blocked cross-customer request (automated coverage already passes).
- Manual Owner scoring validation and dashboard counts after release.
- Independent teammate setup check; Jawad’s fresh PythonAnywhere setup succeeded as reported in the chat. Windows setup has not been tested.
- Complete authenticated hosted workflow, persistence across reload, and role/customer isolation checks. Public access checks are recorded below.
- Team review of the completed official-source list, SRS and final submission. The source list was added after application #1 was released; it does not change that report’s research record.

## Interface update — 16 December 2026

Updated shared navigation, login/signup, role dashboards, application form, scoring settings, assessment and report layouts. Existing fields, CSRF tokens, authorization and scoring rules are retained.

Both automated suites passed after the template changes: 19 + 12 tests, no failures. Thirteen rendered page states were checked at desktop (1440 px) and mobile (390 px) widths using fictional data in a temporary test database. No page-level horizontal overflow was detected; wide tables scroll within their own regions. Representative forms, dashboards and reports were visually inspected. These layout checks use rendered HTML snapshots, not a new manual walkthrough of the live application.

## Earlier runs (historical)

The entries below describe earlier stages, not the current implementation or remaining work.

### Foundation record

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
