# Release checklist

Maintainer: Mohammad Bashar Khan. Updated 16 December 2026.

**Current state:** the local main workflow works and 31 automated tests pass. Final submission sign-off is pending. Online hosting has not been completed.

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
- [ ] Jawad and Muhammad: verify README setup from a fresh checkout.
- [ ] All: check final files for secrets or personal data, confirm teacher repository access and review the demonstration.
- [ ] Jawad: commit/push the final documents and record the final submitted commit.

## Online demonstration (planned)

- [ ] Configure hosting with persistent SQLite and private document storage.
- [ ] Set deployment/session settings for HTTPS and verify access controls.
- [ ] Run the hosted journey and confirm data survives a restart.
- [ ] Add the working URL and update README/SRS deployment scope.

Current code checked: `322c01d`. Final submission commit: not yet selected.
No team sign-off or teacher approval is implied by this checklist.
