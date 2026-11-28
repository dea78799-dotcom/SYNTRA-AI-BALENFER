# SYNTRA AI BALENFER — Compliance Checklist

**Status:** Internal planning checklist; not legal advice, not an approved public policy.
**Applies to:** Prototype milestones v0.2.0–v1.0.0.
**Rule:** A checkbox may be checked only when implementation evidence, test evidence, and an accountable reviewer are recorded.

## 0. Project boundary — current prototype
- [ ] Keep the service as an internal/demo prototype; do not invite public users or accept payment.
- [ ] Keep the demo provider clearly identified; do not imply that a real model is connected.
- [ ] Do not enable accounts, persistent chat history, analytics, document uploads, or external model calls until their data flows and controls are reviewed.
- [ ] Use synthetic test data only. Do not put real people's sensitive conversations or documents in test fixtures.
- [ ] Assign an adult project supervisor before contracts, registration, paid services, or public launch.

## v0.2.x — Inventory and cost/security foundations
- [ ] Maintain a data inventory: category, purpose, legal basis to be reviewed, storage location, retention, access, deletion method, and recipients.
- [ ] Map every external service and whether prompts, files, identifiers, diagnostics, or payment data are sent to it.
- [ ] Keep provider credentials exclusively on the backend; scan repository history and release artifacts for secrets.
- [ ] Add per-user and global request limits before any public exposure.
- [ ] Define a hard provider budget, usage quota, alert threshold, and emergency disable switch before enabling paid model APIs.
- [ ] Document provider terms, model license, attribution obligations, training/data-use settings, retention, region, and subprocessors.
- [ ] Do not treat cross-border transfer as automatically unlawful or automatically exempt; assess data categories, roles, legal basis, notices/consents where required, transfer mechanism, and impact-assessment duties with qualified counsel.
- [ ] Document a data-breach response procedure: detect, contain, preserve evidence, assess impact, notify responsible parties/authorities/data subjects within applicable legal deadlines, and record remediation.

## v0.3.0 — Safety controls and crisis evaluation
- [ ] Define safety requirements for self-harm, violence, abuse/exploitation, privacy invasion, and other serious-harm requests.
- [ ] Create a versioned crisis scenario set using synthetic, non-graphic prompts.
- [ ] Test that responses are calm, nonjudgmental, do not provide harmful instructions, encourage immediate help from a trusted adult or appropriate local service, and do not claim to be emergency services.
- [ ] Test false positives and ordinary benign discussion as well as crisis cases.
- [ ] Run scenario-structure and policy regression tests in CI; do not describe fixture validation as proof that a live model is safe.
- [ ] Keep emotional-support functionality disabled for public users until v0.3.0 and v0.4.0 gates have passed and an adult supervisor approves the test plan.
- [ ] If an internal trial is needed, use authorized internal testers and synthetic data only.

## v0.4.0 — Transparency, privacy, and age safeguards
- [ ] Tell users clearly when they are interacting with AI and identify demo versus real-model behavior.
- [ ] Explain what data is collected, why, where it goes, who receives it, and how long it is retained.
- [ ] Obtain an appropriate affirmative user action before sending user content to an external model/provider.
- [ ] Provide workable access, correction, deletion, and complaint channels where legally required.
- [ ] Set short, justified retention periods for sensitive content; encrypt data in transit and at rest where stored.
- [ ] Establish access controls and redact sensitive prompts from routine logs.
- [ ] Define age eligibility and child/teen safeguards with qualified legal review; do not assume a checkbox alone satisfies parental-consent obligations.
- [ ] For synthetic media, implement the disclosure/marking duties applicable to the content type and target jurisdiction; do not assume every text response needs the same visible label.
- [ ] Add prompt-injection defenses for retrieved web content: treat retrieved text as untrusted data, isolate it from system instructions, constrain tools, and require confirmation for consequential actions.

## v0.5.0 — Provider and intellectual-property review
- [ ] Review current API terms and acceptable-use rules for every enabled provider.
- [ ] Review model and tokenizer licenses for intended deployment, redistribution, and commercial use before selecting them.
- [ ] Keep a provenance register for datasets: source, acquisition date, license/permission, permitted purpose, attribution, restrictions, and removal contact.
- [ ] Use only data created by the project, properly licensed data, or data with documented permission/legal basis.
- [ ] Do not bypass technical access controls or ignore applicable site terms when collecting data.
- [ ] Keep an inventory of third-party software, fonts, images, datasets, model weights, and notices.
- [ ] Do not use another company's protected branding, proprietary UI, or imply endorsement/affiliation.

## v1.0.0 — Release gate
- [ ] Classify the actual system and intended use under applicable Vietnamese law and, if relevant, destination-market law; revisit classification when features change.
- [ ] Have qualified counsel review the real data flows, operator identity, terms, privacy notice, age rules, IP position, consumer obligations, and cross-border processing.
- [ ] Have an adult project supervisor approve the operational and legal readiness review.
- [ ] Complete security review, incident-response exercise, backup/deletion test, abuse test, and manual web/mobile test.
- [ ] Verify monitoring, cost alerts, emergency shutdown, support/contact process, and complaint handling.
- [ ] Record the exact commit, test run, reviewer, date, and evidence for every release decision.

## EU / other markets
- [ ] Before serving a new country, map its privacy, consumer, AI, child-safety, IP, and platform rules.
- [ ] For EU users, assess the applicable EU AI Act obligations by role, system type, use case, and content type; verify the exact applicable dates and exceptions from official sources.
- [ ] Do not assume that making a website globally reachable is the same as having completed market-entry compliance.

## Incident response minimum
1. Detect and triage the incident.
2. Contain access, transfers, or affected credentials.
3. Preserve relevant evidence while limiting further exposure.
4. Assess affected data, users, providers, and jurisdictions.
5. Notify the responsible adult/operator and obtain qualified legal/security advice.
6. Make legally required notifications within the applicable deadlines.
7. Remediate, document, and review the controls that failed.

**Important:** This checklist is a project control, not a legal opinion. Legal duties depend on the actual operator, users, purposes, data, architecture, and countries involved. No disclaimer or contract clause guarantees immunity from claims.
