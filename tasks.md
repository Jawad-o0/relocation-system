# tasks.md — Relocation Assessment Portal

Owner of this file: Muhammad Ahmed Siddiqui. Last updated: 15 December 2026.
Status values: To Do · In Progress · Blocked · In Review · Done. **Done = integrated, checked and documented.**
Target dates are **TBD — the team must agree them** (none are assumed). Evidence links are filled in only when evidence exists.

## Task list
| ID | Req | Description | Owner | Depends on | Target | Status | Completion condition | Evidence |
|---|---|---|---|---|---|---|---|---|
| T-01 | FR-04 | Ask teacher: local demo, simulated payment and classroom scoring acceptable? Record answer. | Absar | — | TBD | To Do | Written answer recorded in specs.md | — |
| T-02 | All | Agree fields, statuses (Draft/Submitted/Under review/Released), form names, scoring table | All | — | TBD | To Do | Team confirms; changes recorded in specs.md | — |
| T-03 | — | Publish shared repo, invite team, share run instructions | Jawad | — | TBD | To Do | All four clone and run starter | — |
| T-04 | FR-01 | Starter: signup/login/logout, roles, CSRF, dashboards, tables (as reported in project base) | Jawad | T-03 | TBD | In Review | Each member runs `python -m unittest -v` and logs in | — |
| T-05 | FR-03, FR-07 | Protected `GET /documents/<id>`; ownership checks; private uploads | Jawad | T-04 | TBD | To Do | Customer B gets denied for A's document by URL | — |
| T-06 | FR-02 | Customer list, form, draft/submit, upload, details/report page | Absar | T-02, T-04 | TBD | To Do | Two separate applications; missing field/file blocks submit | — |
| T-07 | FR-05 | Draft scoring criteria and rules (points, max score, ties) | Muhammad | — | TBD | In Review | Team reviews docs/scoring-worked-examples.md | docs/scoring-worked-examples.md |
| T-08 | FR-05 | Prepare hand-calculated examples incl. ties and boundaries (5 examples) | Muhammad | T-07 | TBD | In Review | Jawad checks them independently | docs/scoring-worked-examples.md; tests/test_owner_rules.py |
| T-09 | FR-05 | Owner scoring settings form `GET/POST /owner/scoring` with server validation | Muhammad | T-02, T-04 | TBD | In Progress | Valid weights saved; blank/negative/>100/decimal/total≠100 rejected in the running app | Validation rules unit-tested; **route not yet run against real starter** |
| T-10 | FR-05 | Enter the four demo destination weights | Muhammad | T-09, Jawad confirms how rows are created | TBD | Blocked | Four rows exist and show on the settings page | — |
| T-11 | FR-04 | Owner payment action `POST /owner/applications/<id>/payment` | Muhammad | T-04, T-06 | TBD | In Progress | Only Owner confirms; reference+time saved; repeat confirm changes nothing | Reference validation unit-tested; **route not yet run** |
| T-12 | FR-08 | Application/payment table on Owner dashboard (`_payment_table.html`) | Muhammad | T-06, T-11 | TBD | In Progress | Table lists non-draft applications from the database | **Not yet run** |
| T-13 | FR-08 | Dashboard counts from saved data; agree definitions (proposal: in-process = Submitted + Under review; completed = Released) | Muhammad with Absar, Jawad | T-02 | TBD | To Do | Counts equal stored applications | — |
| T-14 | FR-08 | Owner checks: dashboard totals, scoring-form validation, payment confirmation | Muhammad | T-09, T-11, T-12 | TBD | To Do | Results sent to Bashar for test-results.md | — |
| T-15 | FR-05 | Compare Jawad's `scoring.py` output with the hand examples | Muhammad, Jawad | T-08, Jawad gives function name/signature | TBD | Not Run (To Do) | All five examples match; any difference sent to Jawad | — |
| T-16 | FR-04, FR-06 | Hand a paid sample application and the weights in use to Bashar; payment wording to Absar | Muhammad | T-11, T-10 | TBD | To Do | Bashar confirms he can review it | — |
| T-17 | FR-06, FR-07 | Reviewer queue, assessment form, report snapshot, release | Bashar | T-05, T-16 | TBD | To Do | Reviewer scores, approves, releases via real routes | — |
| T-18 | FR-06 | Collect permitted research sources (title, URL, access date, note) | Bashar | teacher-approved list | TBD | To Do | Source list agreed before demo | — |
| T-19 | FR-01–08 | Collect results; maintain test-results.md; prepare release-checklist.md | Bashar | T-14 and each member's results | TBD | To Do | Every case has an actual result; failures and retests recorded | — |
| T-20 | — | design.md, README, run instructions | Jawad | — | TBD | To Do | Fresh setup works from README | — |
| T-21 | — | intent.md, specs.md, SRS (BRD, FRD, acceptance criteria) | Absar | T-01, T-02 | TBD | To Do | IDs match across specs.md and SRS | — |
| T-22 | — | Keep this file current; chase blockers | Muhammad | — | ongoing | In Progress | No task marked Done without evidence | — |

## Blockers and open questions
1. **Teacher answer (T-01)** not received — payment stays simulated and labelled as such; nothing claims real payments.
2. **Starter code was not available** when the Owner files were written. Column names, role guard, `base.html` block name, dashboard endpoint and CSRF input are marked `CONFIRM` in `portal/owner.py` and the templates (T-09, T-11, T-12).
3. **Who creates the four `scoring_rules` rows?** The settings form edits existing rows only (T-10).
4. Status/count definitions in T-13 are a proposal, not agreed.

## Risks / known limits
- The simplified design locks applications after submission; corrections need a new application (project base §2).
- Weights are invented demo values, not immigration rules.

## AI assistance record
AI (Claude) drafted `portal/owner.py`, `portal/owner_rules.py`, the Owner templates, the worked examples and this file. **Checked:** 12 unit tests for validation and for the hand-calculated examples pass (run 15 Dec 2026; Python 3.12, standalone, not the real starter); templates render in a stand-alone Jinja test; the two files compile. **Not checked:** routes against the real database, CSRF, role guard, scoring.py comparison.
