# Relocation Assessment Portal — starter

Small local classroom project for Jawad Ali, Absar Ahmed Khan, Muhammad Ahmed Siddiqui and Mohammad Bashar Khan.

## Current state

Working: customer signup/login/logout; staff creation command; protected role dashboards; SQLite schema; classroom scoring function. Eight foundation tests pass. The assessment journey is not built yet. Do not submit this as a completed app.

## Run locally

Python 3.11+ recommended (tested with Python 3.12 on macOS).

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app init-db
python -m flask --app app auth create-staff
python -m flask --app app auth create-staff
python -m flask --app app run --port 5001
```

Choose `owner` for the first staff account and `reviewer` for the second. Supply your own demo emails/passwords when prompted. Open http://127.0.0.1:5001. Sign up a Customer in the UI.

Windows Command Prompt: use `py -m venv .venv` then `.venv\Scripts\activate.bat`; remaining commands start with `python`.

On the prepared local copy the environment already exists; start with activation and init-db. Database creation is idempotent: it preserves existing records. This starter does not migrate future schema changes automatically. Coordinate those changes with Jawad.

```sh
python -m unittest -v
```

## Team file ownership

- Jawad: shared auth/database/scoring, backend checks and integration.
- Absar: `portal/customer.py`, `portal/templates/customer/`, requirements and SRS.
- Muhammad: `portal/owner.py`, `portal/templates/owner/`, payment/settings and tasks.
- Bashar: `portal/reviewer.py`, `portal/templates/reviewer/`, review/report and test coordination.

Each role module is a Flask blueprint (a group of routes). HTML forms post to these routes. Use `require_role(...)` and the existing `csrf` hidden field. Read specs.md and design.md before adding routes.

## Limits

Localhost demonstration only. No public deployment, real payments, real immigration decisions or AI feature. Teacher acceptance of payment/scoring simulations is pending. Locked submissions replace the earlier editable workflow for tonight. Application forms, files, configuration UI, assessments and release still need implementation. No final SRS exists yet.

Keep database, uploads, virtual environment and session key out of Git. Use fictional evidence. Configure HTTPS, rate limiting and other deployment controls before considering public hosting.

## Git handoff

The local Git repository has no remote. One team member creates the shared GitHub/Bitbucket repository, adds its URL as `origin`, invites teammates and pushes the reviewed files. Do not share the local `.venv` or `instance` folder. The supplied zip is a source-only copy.

## References and assistance

Framework reference: [Flask tutorial](https://flask.palletsprojects.com/en/stable/tutorial/). Project requirements come from the teacher's supplied assignment. The starter and planning drafts were prepared with AI assistance; each member should review and understand their code, and follow the course's disclosure rules.

## Owner setup after database initialization

Run `python -m flask --app app owner seed-scoring` once to add the four classroom destinations. Repeating it preserves edited weights. Log in as Owner and open Scoring settings; the dashboard shows submitted applications and simulated payment controls. The customer and reviewer workflows are separate pending work.
