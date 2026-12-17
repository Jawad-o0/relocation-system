# Specifications

Owner: Absar Ahmed Khan. Updated 17 December 2026. Requirements baseline for docs/SRS.docx; test-results.md records verification separately.

The app supports local use and the hosted classroom demonstration at https://jawadxd.pythonanywhere.com/. Hosting does not change the role checks, simulation scope or acceptance criteria.

## 2 Inputs and workflow

### Minimum information to collect

| Item | Fields or rule |
| --- | --- |
| Account | Email and password. The server assigns the role. |
| Application | Full name, highest education, years of work experience and self-reported language level. Each application stores its own values. |
| Evidence | At least one sample PDF; maximum 5 MB per upload request. Save files privately with generated names. Keep the original name only for display. |
| Payment | Pending or Confirmed; demo reference, confirming Owner and confirmation time. No card information. |
| Assessment | Three ratings from 0–5, validation notes, research notes and a reason for each recommended destination. |
| Report | Application ID, customer name, three destinations/pathways, scores, reasons, research sources, reviewer and approval time. |

### Keep only four application statuses

Draft → Submitted → Under review → Released. Payment status is separate; do not create a second set of application statuses for payment.

- Customer: create and save a Draft. Submit only when required fields and at least one valid document exist. Submitted profiles and documents become read-only.

- Owner: confirm a simulated payment for a submitted application and record a demo reference. The customer cannot confirm their own payment.

- Reviewer: open a paid Submitted application to begin review. Check evidence, add ratings and notes, calculate scores and save the draft report. The customer still sees only the status.

- Reviewer: choose Approve and release after checking the draft. The server validates payment, required notes and three distinct recommendations, then saves the approval and changes the status together.

### A simple rule that avoids stale approvals

Lock the application after submission and lock the report after release. Save the scoring weights used with the assessment, so later configuration changes do not rewrite old reports. This deliberately replaces the earlier editing/reapproval design. Corrections after submission are outside tonight’s scope; create a new application. If the teacher requires corrections, add a return-to-draft step with reassessment before release.

## 3 A simple classroom scoring model

These are invented demonstration weights. They are not immigration rules, eligibility checks or advice. The report must say “Classroom demonstration — not an eligibility decision.” The three results are the highest scores within the four configured demo destinations.

| Destination | Education | Experience | Language |
| --- | --- | --- | --- |
| Canada | 40 | 30 | 30 |
| Australia | 30 | 40 | 30 |
| Germany | 40 | 40 | 20 |
| New Zealand | 30 | 30 | 40 |

Use “Skilled-work pathway (demo)” for each destination. The Owner edits these weights; each row must contain whole numbers from 0–100 and add up to 100. The server must reject invalid settings.

### How the reviewer chooses ratings

Education: 0 = not demonstrated, 1 = school, 2 = certificate, 3 = diploma, 4 = bachelor’s, 5 = postgraduate. Experience: completed years capped at 5. Language: 0 = not demonstrated, 1 = basic, 2 = elementary, 3 = intermediate, 4 = advanced, 5 = proficient. These labels are a classroom rubric only. The reviewer records what evidence supports each rating.

### Formula and worked example

Score = (education rating ÷ 5 × education weight) + (experience rating ÷ 5 × experience weight) + (language rating ÷ 5 × language weight). Round to one decimal place. Sort highest first; break equal scores by destination name.

For education 4, experience 3 and language 5: New Zealand = 82.0, Canada = 80.0, Australia = 78.0 and Germany = 76.0. The report shows the first three, each with a short reason. If fewer than three distinct destinations are configured, block report release.

### Research and recommendation notes

Bashar records the title, URL and access date of permitted sources, with a short relevant note. Use teacher-approved material or official destination sources. Do not copy unverified eligibility claims into the report. Official background sources for all four destinations are recorded in docs/research-sources.md, accessed 16 December 2026. Team review and course permission remain to be confirmed. Application #1 was a calculation/workflow test and did not use these sources.

The scoring function, Owner configuration form and Reviewer assessment/report snapshot are implemented. Jawad demonstrated the expected top three through the browser. The sample ratings 4/3/5 were entered to test the formula, not to establish evidence-based ratings for the sample customer.

## 6 Acceptance checks and submission

These functional requirements (FRD) and acceptance checks are the starting point for the SRS. Absar should keep these IDs in specs.md and the final SRS. A planned check is not a passed test.

| ID | The feature is complete when… |
| --- | --- |
| FR-01 | Valid signup/login works; wrong passwords fail; public signup cannot create staff; each role reaches only its own pages. |
| FR-02 | A customer creates two separate applications, saves profile details and submits at least one valid PDF. Missing fields/files stop submission. |
| FR-03 | A second customer cannot retrieve the first customer’s application, document or report, including by changing a URL. |
| FR-04 | Only the Owner confirms payment, with a saved reference and timestamp. Unpaid applications cannot be assessed or released. |
| FR-05 | Only the Owner saves weights; invalid totals are rejected. New calculations use the saved settings; old released reports do not change. |
| FR-06 | The reviewer checks evidence, saves ratings, validation/research notes and reasons, and gets the expected three ranked results. |
| FR-07 | The customer cannot see a draft report. A valid reviewer approval releases it; submitted evidence and released reports stay locked. |
| FR-08 | Dashboards use saved data. Customer sees their own applications; Owner sees total/completed/in-process counts; reviewer sees the queue. |

### How to record tests

Bashar records: requirement ID, commit/version, steps, expected result, actual result, Pass/Fail and evidence. Everyone sends results for their own features. Retest failed checks after fixes. Never mark an unfinished feature as passed.

### Final files

SRS: Absar coordinates BRD, FRD, assumptions, scope, quality requirements and acceptance criteria. All members supply their feature details. Repository: intent.md and specs.md (Absar), design.md (Jawad), tasks.md (Muhammad), test-results.md and release-checklist.md (Bashar). Include source code, requirements.txt and README.md.

Use a branch per person: jawad-backend, absar-customer, ahmed-owner and bashar-reviewer. Merge working changes frequently with Jawad coordinating. Do not commit .venv, the database, session key, uploads or passwords. The shared GitHub repository is https://github.com/Jawad-o0/relocation-system. Confirm teacher access before submission.

Demo order: Customer submits → Owner confirms payment and shows weights → Reviewer checks, scores and releases → Customer opens the three recommendations. Show a second application and one blocked unauthorized action.
