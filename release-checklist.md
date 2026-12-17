# Release checklist

Maintainer: Mohammad Bashar Khan. Updated 17 December 2026.

**Current state:** the local main workflow works and 31 automated tests pass. Final submission sign-off is pending. The PythonAnywhere public site is reachable; authenticated hosted acceptance checks remain unrecorded.

## Completed

- [x] Login and fixed roles implemented.
- [x] Customer applications, private uploads, Owner payment/settings and Reviewer report release integrated.
- [x] Automated access, payment, scoring and report-locking checks pass; see test-results.md.
- [x] Jawad completed the main browser journey through Customer report viewing.
- [x] SRS with BRD, FRD and acceptance criteria is present at docs/SRS.docx.
- [x] Six required root Markdown files are present and updated.
- [x] README includes setup and staff-account creation commands.

## Before final submission

- [x] Official background sources for all four destinations recorded in docs/research-sources.md.
- [ ] Bashar: review the listed sources and confirm course permission. Application #1 used no migration research; use a new application for a researched demonstration.
- [ ] Absar: read the existing SRS, check it against the app and confirm the simulation assumptions with the teacher if required.
- [ ] Absar and Bashar: manually demonstrate a second application and blocked access to another customer's data.
- [ ] Muhammad: check Owner scoring validation and dashboard counts after report release; share results with Bashar.
- [x] Jawad reported a fresh PythonAnywhere clone, dependency installation, database initialization, scoring seed and both staff-account creations succeeded.
- [ ] Another teammate verifies README setup independently; Windows setup remains untested.
- [ ] All: check final files for secrets or personal data, confirm teacher repository access and review the demonstration.
- [ ] Jawad: commit/push the final documents and record the final submitted commit.

## Online demonstration

- [x] PythonAnywhere deployment completed by Jawad; public login and stylesheet independently checked.
- [ ] Confirm hosted records and private uploads survive a Web-tab reload.
- [x] HTTP redirects to HTTPS; public session cookie flags and logged-out access checked (see test-results.md).
- [ ] Verify authenticated role and customer isolation on the hosted app.
- [ ] Run and record the hosted submission/payment/assessment/release/report journey.
- [x] Live URL and deployment scope added to README and SRS; deployment instructions included.

Current code checked: `f7497b0`; documentation updated 17 December 2026. Final submission commit: not yet selected.
No team sign-off or teacher approval is implied by this checklist.
