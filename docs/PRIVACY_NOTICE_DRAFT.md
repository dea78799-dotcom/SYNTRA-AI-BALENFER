# SYNTRA AI BALENFER — Privacy Notice (Draft)

**DRAFT — NOT A PUBLIC PRIVACY NOTICE.** This planning document is incomplete and requires review against the actual deployment, data flows, AI provider contracts, and applicable law before users are invited to submit personal data.

## 1. Current prototype
The v0.1.0 prototype has no account system or persistent chat-history database. The demo API responds through a local demo adapter. Hosting, web-server, or platform logs may still exist depending on where the prototype is run.

Do not assume that a future release has the same data practices.

## 2. Data categories to map before launch
Document whether the service collects:
- Prompt and response content.
- Account identifiers and authentication data.
- Uploaded documents and extracted text.
- Device, diagnostic, and security logs.
- Usage and billing records.

Collect only what is necessary for the feature.

## 3. AI provider data transfer
Before connecting a real model, disclose the provider name, the categories of data sent, purpose, relevant retention and training settings, processing location where known, and any available user controls. Do not send user content to a provider until the data flow and legal basis have been reviewed.

## 4. Retention and deletion
Define retention periods for each data category. Provide a workable deletion and support-request process before adding persistent history or accounts. Do not claim that data is deleted if backups, logs, or provider copies remain outside the deletion workflow.

## 5. Security
Keep credentials server-side, restrict staff access, use transport encryption in production, redact secrets from logs, and maintain an incident-response process. Never request passwords or payment-card details in chat.

## 6. Children and age rules
The operator must determine age eligibility, consent requirements, and safeguards with qualified legal guidance before public launch. Do not target children with paid features or collect children's personal information without an approved compliance plan.

## 7. Operator and contact
Before publication, identify the actual legal operator, contact channel, privacy-request process, and relevant supervisory or complaint channels required by applicable law.

## 8. Review checklist
This notice must be rewritten after the final database, hosting provider, analytics, model provider, retention schedule, and account features are selected. It must not be published unchanged.
