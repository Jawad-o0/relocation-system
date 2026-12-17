# Intent

Owner: Absar Ahmed Khan. Updated 16 December 2026. Current scope; update if the team or teacher changes it.

## 1 Tonight’s project base

Relocation Assessment Portal — submission scope updated 17 December 2026. Team: Jawad Ali, Absar Ahmed Khan, Muhammad Ahmed Siddiqui and Mohammad Bashar Khan.

Our target is a small working classroom prototype that demonstrates one complete assessment journey. This base narrows the earlier work plan for tonight. We still need every required role and feature, but we will keep each screen and process simple.

### Business requirements (BRD)

- BR-01: A customer can submit more than one relocation assessment application and view their own progress and released report.

- BR-02: The Business Owner can confirm payment, see assessment totals and change scoring weights.

- BR-03: A reviewer can check the customer’s information and documents, record research, calculate scores and approve three recommendations before the customer sees the report.

### Smallest version for tonight

Use Python, Flask, SQLite and plain HTML/CSS templates in one project. Pages submit ordinary forms to the same application. No separate React frontend, mobile app or separate API server is needed. This is the selected starter setup, not a technology required by the teacher.

- Keep: email/password login, fixed roles, three dashboards, multiple applications, profile and document submission, payment confirmation, scoring settings, reviewer assessment and report release.

- Leave out: AI drafting, online card payments, email verification/reset, notifications, chat, charts, PDF report export and application filing. Display the report as a simple web page. The online classroom demonstration is hosted at https://jawadxd.pythonanywhere.com/; the local setup remains available.

### Assumptions to confirm immediately

Absar should confirm whether simulated payment confirmation and clearly labelled classroom scoring meet the teacher’s expectations. The application supports local and hosted demonstrations. These choices are not confirmed teacher requirements. If real payments or real immigration eligibility rules are required, the team must discuss the deadline and scope.

Use fictional customer details and sample evidence. For now, keep one Owner and one Reviewer account created from the command line. Public signup always creates a Customer.
