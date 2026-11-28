# AI Safety & Legal Readiness — v0.2.0 draft

**Status:** Internal product-design baseline. Not legal advice and not a final legal policy.

## Product positioning
- SYNTRA AI BALENFER is an independent SYNTRA GROUP project.
- Do not claim affiliation, sponsorship, endorsement, or partnership with OpenAI, Google, Gemini, or another provider unless a written agreement exists.
- Do not copy another company's name, logo, protected interface, marketing text, or proprietary product design.
- Provider names may be used only where necessary and accurately to identify a supported integration, subject to that provider's current brand and API terms.

## User-facing AI notice
- Clearly identify whether a response comes from a demo, a named model provider, or another source.
- Explain that AI output can be inaccurate, incomplete, or outdated.
- Users should verify important information before relying on it.
- The service is not a substitute for qualified legal, medical, financial, or other professional advice.
- Do not promise perfect accuracy, uninterrupted availability, or guaranteed outcomes.

## Data protection by design
- Collect only data needed for a clearly stated feature.
- Before any real model integration, disclose which provider receives prompts/files, what data is sent, and the provider's applicable retention/training terms.
- Obtain clear user action before sending uploaded documents to an external AI provider.
- Do not ask users to submit passwords, payment-card details, government identifiers, or confidential third-party information.
- Provide a practical way to request deletion before introducing persistent chat history.
- Never put API keys or service credentials in web code, Android packages, logs, or public repositories.
- Redact secrets and unnecessary personal data from logs.

## Content and intellectual property
- Users must have rights or permission to submit content they upload.
- Do not knowingly generate or distribute material that infringes copyright, trademarks, privacy, or other rights.
- Do not reproduce a competitor's protected branding or imply that SYNTRA is an official version of another AI product.
- Keep an internal record of third-party libraries, licenses, model providers, and required attribution.

## Safety and abuse controls
- Add rate limits and abuse monitoring before public access.
- Block or safely redirect requests that would facilitate serious harm, illegal activity, or privacy abuse.
- Do not execute user-submitted code on the production host. Any future code execution must use an isolated, resource-limited sandbox.
- Add file-type, size, and content checks before enabling document uploads.

## Release gate
Do not launch a public paid service until an adult responsible for the project and a qualified legal professional have reviewed:
1. The operating entity and who is legally responsible for the service.
2. Terms of use, privacy notice, age requirements, and complaint/contact process.
3. Provider API terms, branding rules, data processing, retention, and regional availability.
4. Consumer protection, privacy, intellectual-property, tax, and payment obligations applicable to the launch market.
5. Security controls, incident response, backups, and deletion workflow.

## Risk statement
A disclaimer or terms page does not remove legal responsibility and cannot guarantee protection from a lawsuit. The best risk reduction is lawful data use, accurate claims, clear consent, security controls, documented provider compliance, and qualified review before launch.
