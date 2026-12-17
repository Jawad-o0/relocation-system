# Design

Owner: Jawad Ali. One Flask app renders HTML forms; SQLite stores five tables. No separate API server.

## Relationships

A user has many applications. An application has many documents and at most one assessment. Scoring rules are global; each assessment stores a snapshot of rules/results. Staff roles use the same users table.

## Current implementation

Auth uses Werkzeug password hashes and signed Flask sessions. CSRF tokens protect POST forms. Roles are loaded from the database, not from the browser. Public signup hardcodes customer. Staff accounts are created through the local CLI. The role dashboards read database counts. Protected document access, customer ownership checks and release checks are implemented and covered by the automated workflow tests.

## 5 Shared files and connection rules

Keep one repository. Jawad owns shared changes in auth.py, db.py, schema.sql, scoring.py, base.html and style.css. Others work mainly in their role’s Python module and templates folder. Ask before changing a shared field or status.

| Owner | Files and planned routes |
| --- | --- |
| Absar | portal/customer.py and templates/customer/. GET/POST /customer/applications/new; GET/POST /customer/applications/<id>; POST /customer/applications/<id>/submit; GET /customer/applications/<id>/report. |
| Muhammad | portal/owner.py and templates/owner/. GET/POST /owner/scoring; POST /owner/applications/<id>/payment. Add the application/payment table to the Owner dashboard. |
| Bashar | portal/reviewer.py and templates/reviewer/. GET/POST /reviewer/applications/<id>; POST /reviewer/applications/<id>/release. Add the review queue to the Reviewer dashboard. |
| Jawad | Shared helpers, authorization and integration. Add protected GET /documents/<id> and wire it into the app. Help each owner implement database operations and release checks. |

The role modules are integrated. The table above records the original route contract; the exact implemented Reviewer save/release routes are listed below. Use Flask forms and redirects; a separate JSON API is unnecessary.

### Use the same names everywhere

- Customer form: full_name, education, experience_years, language_level and document. Document upload requires multipart/form-data. Every POST form includes the existing hidden csrf field.

- Owner forms: payment_reference; education_weight, experience_weight and language_weight for each configured destination. Reject changes to destination IDs supplied by untrusted input.

- Reviewer form: education_rating, experience_rating, language_rating, validation_notes, research_notes and three recommendation reasons. Recalculate scores on the server; never trust scores sent by the browser.

### Checks that must happen on the server

Use the signed-in user ID when saving or reading customer applications. Check ownership before returning any application, report or document. Check the role on every Owner/Reviewer action. Reject edits to locked records, unpaid reviews and incomplete releases even if a user changes the URL or form manually.

Use the five existing tables: users, applications, documents, scoring_rules and assessments. Save rule_snapshot and recommendations as JSON text in the assessment. Keep uploaded files under ignored instance/uploads/, outside static/. Validate PDF content and size; do not rely only on a filename extension.

## Implemented reviewer and document integration (supersedes the earlier planned routes)

- GET /documents/<doc_id>: owning Customer, or Reviewer for paid Submitted/Under review/Released applications. Other users receive 404; anonymous users are redirected to login. Private no-store PDF response.
- GET /reviewer/applications/<app_id>: read-only display.
- POST /reviewer/applications/<app_id>/save: validate fields, verify page tokens, calculate server-side ranking and save the draft/rule snapshot. First save changes Submitted to Under review.
- POST /reviewer/applications/<app_id>/release: verify saved content and its page token, then approve and release atomically.

SQLite BEGIN IMMEDIATE runs before reads in save/release. A SHA-256 fingerprint of the assessment and application state rejects stale page submissions; a rules fingerprint detects settings changes before draft saving. These are concurrency checks, not substitutes for role checks or CSRF. Reasons use deterministic destination-based field names, never rank positions. Final release validates saved scores against the saved rules. No schema migration is required.

## Hosting status — 17 December 2026

The classroom demonstration is hosted at https://jawadxd.pythonanywhere.com/. PythonAnywhere loads app.py through WSGI, using the project virtual environment. SQLite, the session key and PDFs remain under the private instance directory; only portal/static is mapped publicly. The public login page and stylesheet were checked on 17 December 2026. Full hosted workflow and persistence-after-reload checks remain unrecorded. Deployment and update instructions are in docs/deployment.md.

## Interface styling

The shared stylesheet uses warm neutral backgrounds, dark green actions, clear status labels and responsive forms. Templates retain ordinary HTML form submissions. Wide tables scroll on small screens; report sections stack vertically. Fonts and styling load locally without an external service.
