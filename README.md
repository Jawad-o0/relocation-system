# Relocation Assessment Portal

Small classroom web application for Jawad Ali, Absar Ahmed Khan, Muhammad Ahmed Siddiqui and Mohammad Bashar Khan.

## Live demonstration

**Website:** https://jawadxd.pythonanywhere.com/

Hosted on PythonAnywhere using Python 3.12, Flask and SQLite. Customer accounts are created through signup. Staff accounts are created with the CLI; share demonstration passwords privately, not in this repository. Use fictional profiles and evidence.

On 17 December 2026 the public login page and stylesheet responded successfully and HTTP redirected to HTTPS. The complete hosted assessment journey and persistence across a server reload still need to be recorded. See [test-results.md](test-results.md).

For deployment paths, updates and renewal, see [docs/deployment.md](docs/deployment.md).

## Current state

Implemented: authentication, customer applications/uploads, Owner payment/settings, protected documents, reviewer assessment and report release. The complete journey passes automated Flask-client tests; 31 tests pass in total. Jawad completed the main browser journey on 16 December 2026, including Reviewer release and Customer report viewing. The SRS is in [docs/SRS.docx](docs/SRS.docx). Remaining checks and submission work are listed in [release-checklist.md](release-checklist.md).

## Run locally

Python 3.11+ recommended (tested with Python 3.12 on macOS).

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app init-db
python -m flask --app app owner seed-scoring
python -m flask --app app auth create-staff
python -m flask --app app auth create-staff
python -m flask --app app run --port 5001
```

Choose `owner` for the first staff account and `reviewer` for the second. Supply your own demo emails/passwords when prompted. Open http://127.0.0.1:5001. Sign up a Customer in the UI.

Windows Command Prompt: use `py -m venv .venv` then `.venv\Scripts\activate.bat`; remaining commands start with `python`.

On the prepared local copy the environment already exists; start with activation and init-db. Database creation is idempotent: it preserves existing records. This app does not migrate future schema changes automatically. Coordinate those changes with Jawad.

```sh
python -m unittest -v
python -m unittest discover -s tests -v
```

## Team file ownership

- Jawad: shared auth/database/scoring, backend checks and integration.
- Absar: `portal/customer.py`, `portal/templates/customer/`, requirements and SRS.
- Muhammad: `portal/owner.py`, `portal/templates/owner/`, payment/settings and tasks.
- Bashar: `portal/reviewer.py`, `portal/templates/reviewer/`, review/report and test coordination.

Each role module is a Flask blueprint (a group of routes). HTML forms post to these routes. Use `require_role(...)` and the existing `csrf` hidden field. Read specs.md and design.md before adding routes.

## Limits

Runs locally and as a PythonAnywhere classroom demonstration. Real payments, real immigration decisions and AI drafting are not implemented. Teacher acceptance of payment/scoring simulations has not been recorded. Submitted applications and released reports are locked. The main browser journey passed; the remaining manual checks are listed in test-results.md.

Keep database, uploads, virtual environment and session key out of Git. Use fictional evidence. The hosted session must use HTTPS and Secure cookies. Login rate limiting, email verification and account recovery are not implemented; this remains a classroom prototype.

## Git handoff

The shared repository is https://github.com/Jawad-o0/relocation-system. Push feature branches and review a pull request into main. Do not share the local `.venv` or `instance` folder. The repository is the source of truth for submission.

## References and assistance

Framework reference: [Flask tutorial](https://flask.palletsprojects.com/en/stable/tutorial/). Project requirements come from the teacher's supplied assignment. The starter and planning drafts were prepared with AI assistance; each member should review and understand their code, and follow the course's disclosure rules.

## Owner setup after database initialization

Run `python -m flask --app app owner seed-scoring` once to add the four classroom destinations. Repeating it preserves edited weights. Log in as Owner and open Scoring settings; the dashboard shows submitted applications and simulated payment controls. Customer submission, reviewer assessment and report release are integrated.

## Reviewer workflow

1. Customer submits an application with sample PDF evidence. Owner confirms demo payment.
2. Reviewer opens the paid application and its protected document links. Opening the page does not change status.
3. Enter ratings and notes, then Save and calculate draft. This changes status to Under review.
4. Add reasons beside the calculated destinations and save again. Reasons follow destination names if ranking changes.
5. Check the saved results, then Approve and release saved report. Unsaved form edits are not included.
6. Customer opens the released report. It shows the approving reviewer and timestamp.

An outdated page returns HTTP 409: reload and review the latest draft/settings. Save/release are transactional, and release verifies the exact saved draft shown by the page token. Released reports retain their rule snapshot. Owners cannot view evidence; only the owning customer and a reviewer of paid, submitted applications can.

No database schema change or reset is needed for this update. The unused original files under top-level templates/reviewer/ are not loaded; active templates live under portal/templates/reviewer/.
