# Test Results

Project: Relocation Assessment Portal (classroom prototype)
Maintained by: Mohammad Bashar Khan (coordinates; each member supplies results for their own features)

> **Manual scenario plan:** individual rows below have not yet been signed off. The latest automated results and Jawad’s successful main browser walkthrough are recorded in [../test-results.md](../test-results.md). The Not Run labels here mean these individual planned cases have not been separately recorded; they do not mean the application has never been tested.
> A case becomes Pass/Fail only after someone runs it and records the actual result, commit and evidence.
> Expected results come from the agreed requirements (specs.md / SRS), not from current code behaviour.

## How to record a result
For each run fill in: Tester, Date, Commit, Environment, Actual result, Status (Pass / Fail / Not Run), Evidence link.
Failures must be linked to a task ID in tasks.md, and the retest recorded as a new row in the Retest log.
Do not mark an unfinished feature as Pass. Screenshots support evidence but do not replace a runnable check.

**Default environment (update if different):** Python 3.11+, Flask, SQLite, local run on `http://127.0.0.1:5001`.
**Starting data (all fictional):** one Owner, one Reviewer (created with `flask --app app auth create-staff`), customers created via Sign up.

## Individual scenario sign-off summary
| Status | Count |
|---|---|
| Pass | 0 |
| Fail | 0 |
| Not Run | 38 |

Update the counts after each test session.

## Test cases

Lead / helper follows the team plan. Fields not yet known are left blank on purpose.

### FR-01 Signup, login, role access
| Test ID | Req | Lead / helper | Steps | Expected result | Status |
|---|---|---|---|---|---|
| TC-AUTH-01 | FR-01 | Jawad / Absar | Sign up with valid email and password | Customer account created; lands on Customer dashboard | Not Run |
| TC-AUTH-02 | FR-01 | Jawad / Absar | Log in with wrong password | Login rejected with clear message | Not Run |
| TC-AUTH-03 | FR-01 | Jawad / Absar | Sign up form with a tampered `role` value (e.g. owner) | Account is still a Customer | Not Run |
| TC-AUTH-04 | FR-01 | Jawad / Absar | Log in as each role; open another role's dashboard URL | Each role reaches only its own pages; others denied | Not Run |

### FR-02 Multiple applications and submission
| Test ID | Req | Lead / helper | Steps | Expected result | Status |
|---|---|---|---|---|---|
| TC-CUS-01 | FR-02 | Absar / Jawad | Create two applications with different values; save both | Two independent applications; neither overwrites the other | Not Run |
| TC-CUS-02 | FR-02 | Absar / Jawad | Submit with a missing required field | Submission stopped; error shown beside the field | Not Run |
| TC-CUS-03 | FR-02 | Absar / Bashar | Submit with no document | Submission stopped | Not Run |
| TC-CUS-04 | FR-02 | Absar / Bashar | Upload a non-PDF renamed to `.pdf` | Rejected (content validated, not only extension) | Not Run |
| TC-CUS-05 | FR-02 | Absar / Bashar | Upload a PDF over 5 MB | Rejected with clear message | Not Run |
| TC-CUS-06 | FR-02, FR-07 | Absar / Jawad | After submit, try to edit profile or documents (including by manual POST) | Rejected; record is read-only | Not Run |

### FR-03 Customer isolation
| Test ID | Req | Lead / helper | Steps | Expected result | Status |
|---|---|---|---|---|---|
| TC-ISO-01 | FR-03 | Jawad / Absar | Customer B opens Customer A's application URL | Denied | Not Run |
| TC-ISO-02 | FR-03 | Jawad / Absar | Customer B opens Customer A's `/documents/<id>` | Denied | Not Run |
| TC-ISO-03 | FR-03 | Jawad / Absar | Customer B opens Customer A's report URL | Denied | Not Run |
| TC-ISO-04 | FR-03 | Jawad / Absar | Open an uploaded file path directly (no static access) | File is not publicly reachable | Not Run |

### FR-04 Payment gate
| Test ID | Req | Lead / helper | Steps | Expected result | Status |
|---|---|---|---|---|---|
| TC-PAY-01 | FR-04 | Muhammad / Jawad | Owner confirms payment with a demo reference | Saved with reference, confirming Owner and timestamp | Not Run |
| TC-PAY-02 | FR-04 | Muhammad / Jawad | Customer attempts to confirm own payment (manual POST) | Rejected | Not Run |
| TC-PAY-03 | FR-04 | Muhammad / Jawad | Confirm an already-confirmed application again | Handled safely; no duplicate or overwrite | Not Run |
| TC-PAY-04 | FR-04 | Bashar / Jawad | Reviewer tries to assess or release an unpaid application | Rejected by the server | Not Run |

### FR-05 Scoring configuration and calculation
| Test ID | Req | Lead / helper | Steps | Expected result | Status |
|---|---|---|---|---|---|
| TC-SCO-01 | FR-05 | Muhammad / Jawad | Owner saves valid weights (each row whole numbers 0-100, sum 100) | Saved; success shown only if saved | Not Run |
| TC-SCO-02 | FR-05 | Muhammad / Jawad | Save weights with a row not totalling 100, a negative, a blank, a value over 100 | Each rejected with clear message | Not Run |
| TC-SCO-03 | FR-05 | Muhammad / Jawad | Reviewer or Customer posts to the scoring route | Rejected | Not Run |
| TC-SCO-04 | FR-05 | Muhammad / Jawad | Education 4, experience 3, language 5 with default weights | NZ 82.0, Canada 80.0, Australia 78.0, Germany 76.0; top three shown | Not Run |
| TC-SCO-05 | FR-05 | Muhammad / Jawad | Ratings 5, 5, 5 with default weights (tie at 100.0 for all) | Tie broken by destination name; top three: Australia, Canada, Germany | Not Run |
| TC-SCO-06 | FR-05 | Muhammad / Bashar | Change weights after a report is released | Released report unchanged (uses saved rule snapshot) | Not Run |

Note: expected values in TC-SCO-04 are the worked example in the project base. TC-SCO-05 is derived from the base formula and tie rule; Muhammad should confirm it against his own hand-calculated examples.

### FR-06 Reviewer assessment
| Test ID | Req | Lead / helper | Steps | Expected result | Status |
|---|---|---|---|---|---|
| TC-REV-01 | FR-06 | Bashar / Jawad | Reviewer queue lists paid Submitted applications | Correct applications shown; data matches stored records | Not Run |
| TC-REV-02 | FR-06 | Bashar / Absar | Reviewer opens a permitted PDF through the protected route | Document opens for reviewer only | Not Run |
| TC-REV-03 | FR-06 | Bashar / Muhammad | Save ratings (0-5), validation notes, research notes, three reasons | Draft saved; server recalculates scores; three ranked results shown | Not Run |
| TC-REV-04 | FR-06 | Bashar / Jawad | Post tampered scores in the form | Browser scores ignored; server values used | Not Run |
| TC-REV-05 | FR-06 | Bashar / Jawad | Submit rating outside 0-5 or blank | Rejected | Not Run |

### FR-07 Release and report visibility
| Test ID | Req | Lead / helper | Steps | Expected result | Status |
|---|---|---|---|---|---|
| TC-REL-01 | FR-07 | Bashar / Absar | Customer opens report while only a draft exists | Draft hidden; customer sees status only | Not Run |
| TC-REL-02 | FR-07 | Bashar / Jawad | Approve and release with all required items | Approval saved and status changes to Released together | Not Run |
| TC-REL-03 | FR-07 | Bashar / Jawad | Release with missing notes or fewer than three distinct destinations | Rejected by the server; stays Under review | Not Run |
| TC-REL-04 | FR-07 | Bashar / Jawad | Release an unpaid application by manual POST | Rejected | Not Run |
| TC-REL-05 | FR-07 | Bashar / Absar | Customer views released report | Shows application ID, name, three destinations/pathways, scores, reasons, sources, reviewer, approval time and the text "Classroom demonstration — not an eligibility decision." | Not Run |
| TC-REL-06 | FR-07 | Bashar / Jawad | Edit a released report or submitted evidence by manual POST | Rejected; locked | Not Run |

### FR-08 Dashboards and full workflow
| Test ID | Req | Lead / helper | Steps | Expected result | Status |
|---|---|---|---|---|---|
| TC-DASH-01 | FR-08 | All | Compare Owner total / in-process / completed counts with stored data | Counts match; completed means Released | Not Run |
| TC-DASH-02 | FR-08 | Absar / Jawad | Customer dashboard shows own applications only | No other customer's data | Not Run |
| TC-E2E-01 | FR-01 to FR-08 | All | Submit, Owner confirms payment, Reviewer assesses and releases, Customer opens report; repeat with a second application | All steps succeed; dashboards consistent; one unauthorized action blocked | Not Run |

## Detailed run log
Copy this block once per executed case.

```
Test ID:
Requirement ID:
Tester:
Date:
Commit / version:
Environment:
Starting data (application IDs, accounts):
Steps run:
Expected result:
Actual result:
Status: Pass | Fail | Not Run
Evidence (link or file):
Linked task (if Fail):
```

## Retest log
| Test ID | Failure description | Linked task | Fix commit | Retest date | Retest result |
|---|---|---|---|---|---|
| | | | | | |

## Known failures
None recorded. Any Critical failure (isolation, payment gate, release checks, locking) must stay listed here and blocks a release recommendation.

## Scope notes
- Starter foundation tests (`python -m unittest -v`) cover only what the starter provides. Record their actual output here when run; they do not replace the cases above.
- Out of scope, so not tested: AI drafting, card payments, email verification/reset, notifications, chat, charts, PDF export, application filing, public deployment, corrections after submission.

## AI assistance record
| Date | What AI helped with | Who | What was checked or corrected by a person |
|---|---|---|---|
| 2026-12-15 | Drafted the structure of this test plan | Bashar | (fill in after review: cases compared with specs.md and FR IDs) |
