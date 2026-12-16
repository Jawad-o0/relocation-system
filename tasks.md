# Project tasks

Maintainer: Muhammad Ahmed Siddiqui. Updated 16 December 2026.
Implemented means the code is integrated; it does not mean every manual acceptance case is signed off. Evidence is in test-results.md. Earlier task history remains available in Git.

## Completed implementation

| Work | Original lead / support | Evidence |
| --- | --- | --- |
| Shared app, authentication, schema and integration | Jawad | Foundation and integration tests pass |
| Customer applications, upload and report pages | Absar / Jawad | Automated checks; Jawad’s submission and report walkthrough |
| Owner payment, scoring settings and dashboard | Muhammad / Jawad | Owner integration/rule tests; manual payment confirmation |
| Protected document access | Jawad | Access tests; Reviewer PDF opened in walkthrough |
| Reviewer assessment, saved draft and release | Bashar / Jawad | Workflow tests; Jawad completed the Reviewer demonstration |
| SRS draft and diagrams | Prepared with Jawad; Absar to review | docs/SRS.docx is in the repository |
| Test summary and current submission checklist | Maintained for Bashar with Jawad | test-results.md and release-checklist.md updated |

## Remaining work and handoff order

| Person | What to do | Depends on / handoff |
| --- | --- | --- |
| Absar Ahmed Khan | Review the existing SRS against the screens; check BRD/FRD/acceptance criteria and clarify simulation assumptions with the teacher if needed. No new SRS from scratch. Demonstrate a second Customer application. | Send corrections and the application-test outcome to Jawad/Bashar. |
| Muhammad Ahmed Siddiqui | Check Owner counts after release and valid/invalid scoring settings. Help verify a fresh setup from README; update task status from actual evidence. | Send results to Bashar; coordinate settings changes so they do not interrupt another demo. |
| Mohammad Bashar Khan | Review the completed official-source list in docs/research-sources.md, confirm course permission and review assessment notes. Record remaining manual access checks and collect everyone’s results; finish the root release checklist. | The Reviewer feature already works. Research and final verification remain; do not rebuild it. |
| Jawad Ali | Coordinate fixes, prepare online hosting, verify persistent storage/access, update deployment details in README/SRS and push final artifacts. | Hosting account/configuration first; test the hosted workflow before claiming a live release. |
| Everyone | Explain their own feature, rehearse the short demo and confirm submission access. | After final tests and documents; record final submitted commit. |

The local main journey is complete. Automated tests: 31 pass on 322c01d. Optional AI drafting remains omitted. Payment and scoring remain classroom simulations.
