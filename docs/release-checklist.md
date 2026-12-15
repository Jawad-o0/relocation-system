# Release Checklist

Project: Relocation Assessment Portal (classroom prototype)
Maintained by: Mohammad Bashar Khan (coordinates); team reviews
Release type: local classroom demonstration. Not a public deployment.

## Proposed release decision
**HOLD.** No checks have been run and no evidence exists yet. Change this only after the gates below are Pass with linked evidence.

| Item | Value |
|---|---|
| Release commit / tag | _to be filled_ |
| Date | _to be filled_ |
| Decision | HOLD |
| Decided by | _team, after review_ |

## 1. Scope being released
Email/password signup and login; three fixed roles; dashboards for each role; multiple applications per customer; profile and PDF document submission; simulated payment confirmation; Owner scoring weights; reviewer assessment; three ranked recommendations; approval and release; released report as a web page.

Not included: AI drafting, card payments, email verification/reset, notifications, chat, charts, PDF export, application filing, public deployment, corrections after submission.

Simulations and assumptions to state in the demo:
- Payment is simulated (Owner records a demo reference). No real payments.
- Scoring weights are invented classroom values, not immigration rules. Reports say "Classroom demonstration — not an eligibility decision."
- Teacher confirmation of the local demo, simulated payment and classroom scoring: **not recorded yet** (Absar to record the answer).
- Research sources: **not selected yet.** Source list to be agreed before the demo.

## 2. Release gates (all must be Pass)
| Gate | Requirement | Test IDs | Result | Evidence |
|---|---|---|---|---|
| Signup / login / role access | FR-01 | TC-AUTH-01 to 04 | Not Run | |
| Multiple applications and submission rules | FR-02 | TC-CUS-01 to 06 | Not Run | |
| **Customer isolation (critical)** | FR-03 | TC-ISO-01 to 04 | Not Run | |
| **Payment gate (critical)** | FR-04 | TC-PAY-01 to 04 | Not Run | |
| Scoring and configuration | FR-05 | TC-SCO-01 to 06 | Not Run | |
| Reviewer assessment | FR-06 | TC-REV-01 to 05 | Not Run | |
| **Release rules and locking (critical)** | FR-07 | TC-REL-01 to 06 | Not Run | |
| Dashboards and full workflow | FR-08 | TC-DASH-01, 02, TC-E2E-01 | Not Run | |

Rule: if any critical gate (isolation, payment, release/locking) fails or is Not Run, the decision stays HOLD. Failed checks stay visible in test-results.md.

## 3. Documents match the code
- [ ] intent.md, specs.md, design.md, tasks.md, test-results.md, release-checklist.md present at repo root
- [ ] SRS in `docs/` with BRD, FRD, quality requirements, assumptions and acceptance criteria
- [ ] Requirement IDs (BR-01 to BR-03, FR-01 to FR-08) consistent across specs.md, SRS and test-results.md
- [ ] tasks.md statuses honest; every Done task has evidence
- [ ] Each member can explain one requirement, their implementation, a test result and a limitation

## 4. Repository and configuration
- [ ] README has setup steps, demo-account creation and known limitations
- [ ] `requirements.txt` present; example environment file has placeholders only
- [ ] `.gitignore` excludes `.venv`, the database file, session key, `instance/uploads/`, local env files
- [ ] No passwords, secrets, real personal documents or real data committed
- [ ] Teacher has repository access
- [ ] Final commit / tag identified above

## 5. Fresh-setup check
Run from a fresh checkout using only the README:
- [ ] Create venv and install requirements
- [ ] `python -m flask --app app init-db`
- [ ] Create Owner and Reviewer (`auth create-staff` twice)
- [ ] Run on port 5001; sign up a Customer; all three roles log in
- [ ] Starter foundation tests run: `python -m unittest -v` (record output in test-results.md)

## 6. Known limitations (each needs an owner and a next step)
| Limitation | Owner | Next step |
|---|---|---|
| Payment is simulated | Muhammad | State clearly in demo; real payments out of scope |
| Scoring weights are classroom values | Muhammad | Label in app and report |
| No corrections after submission; customer creates a new application | Absar | Add return-to-draft with reassessment only if teacher requires it |
| One Owner and one Reviewer from command line | Jawad | Document in README |
| Research sources not yet selected | Bashar | Agree source list with team/teacher |
| _add others found during testing_ | | |

## 7. Recovery and reset
- Last working build: identify by tag or commit and record here: _to be filled_. Restore with `git checkout <tag>`.
- Reset demo data: stop the app, delete the local SQLite database file and `instance/uploads/`, then run `init-db` and `auth create-staff` again. (`init-db` alone preserves records and is not a reset.) Confirm the exact database path in the README.
- If a critical gate fails: hold the demonstration release, fix on a branch, retest, update test-results.md.

## 8. Evidence links
- test-results.md: _link to final version_
- Handoff evidence (application IDs, steps, results): _link_
- Pull requests merged: _links_
- Screenshots (supporting only): _links_

## 9. Sign-off
| Member | Reviewed | Date |
|---|---|---|
| Jawad Ali | | |
| Absar Ahmed Khan | | |
| Muhammad Ahmed Siddiqui | | |
| Mohammad Bashar Khan | | |
