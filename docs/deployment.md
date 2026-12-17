# Hosting and updates

Updated 17 December 2026. Live demonstration: https://jawadxd.pythonanywhere.com/

## Current setup

| Setting | Value |
| --- | --- |
| Host | PythonAnywhere free account, username jawadxd |
| Python | 3.12 |
| Source and working directory | /home/jawadxd/relocation-system |
| Virtual environment | /home/jawadxd/relocation-system/.venv |
| WSGI configuration | /var/www/jawadxd_pythonanywhere_com_wsgi.py |
| Public static mapping | /static/ → /home/jawadxd/relocation-system/portal/static |
| Private database | /home/jawadxd/relocation-system/instance/portal.sqlite |
| Private uploads | /home/jawadxd/relocation-system/instance/uploads/ |
| Private session key | /home/jawadxd/relocation-system/instance/session.key |

The database and files belong to the hosted copy; local Mac data is separate. Do not map instance or uploads as public static files. Authentication and permission checks serve evidence through /documents/<id>.

## WSGI configuration

The Web tab uses this configuration rather than the local Flask development server:

```python
import sys

project_path = "/home/jawadxd/relocation-system"
if project_path not in sys.path:
    sys.path.insert(0, project_path)

from app import app as application
application.config.update(DEBUG=False, SESSION_COOKIE_SECURE=True)
```

Force HTTPS is enabled in the Web tab. Staff accounts are created through the CLI as explained in README. Never add demonstration passwords to Git.

## Deploy a later update

After the changes are merged into main, open a PythonAnywhere Bash console:

```sh
cd ~/relocation-system
git pull --ff-only origin main
source .venv/bin/activate
```

If requirements.txt changed, run `python -m pip install -r requirements.txt`. Then click **Web → Reload** and check the site. Pushing to GitHub alone does not update this deployment. Ordinary pulls do not replace the ignored instance folder. Schema changes need a separate migration; init-db preserves existing records and is not a migration or reset.

## Availability and renewal

The Web page initially displayed 16 January 2027 as the expiry date. Check its current date and click “Run until 1 month from today” before expiry to keep the free app active. The site runs independently of the developer’s laptop.

## Final hosted check

Use fictional data. Create and submit an application with a sample PDF; confirm payment as Owner; save and release an assessment as Reviewer; view it as Customer. Check a second application and blocked cross-customer access. Reload the web app and confirm the records and authorized PDF still open. Record actual outcomes in the root test-results.md; do not reset the database for this check.

Public availability checks passed on 17 December 2026. The authenticated journey and reload-persistence check are not yet recorded. This is a classroom demonstration, not a production migration service.

Setup reference: [PythonAnywhere Flask documentation](https://help.pythonanywhere.com/pages/Flask/). Renewal reference: [free account features](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/).
