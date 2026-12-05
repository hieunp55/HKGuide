# 01. Compliance & Security Checklist (FWD HK)

Tags: **[Regulation]** is derived from the cited regulation. **[Best practice]** is a recommendation. Details and sources are in [01-compliance-security.md](01-compliance-security.md). For GL14, GL20/CRAF and AML/CFT, the linked originals were unavailable: treat every tagged item in those areas as a candidate control to validate with Compliance, not a verified requirement. For each item, record the owner and the evidence (link, ticket or document).

## Outsourcing (GL14)

- [ ] [Regulation] (GL14) Keep a register of all vendor services and subcontractors that touch FWD systems or data.
- [ ] [Regulation] (GL14) Confirm each subcontractor is approved and controlled under the agreed vendor-control process.
- [ ] [Regulation] (GL14) Document a contingency plan for each service, including the steps to continue or recover service on failure.
- [ ] [Regulation] (GL14) Make sure records and data relevant to FWD services can be made available for IA audit access.

## Cybersecurity (GL20 / CRAF)

- [ ] [Regulation] (GL20) Identify all systems, on-premises and cloud, that support FWD HK insurance business.
- [ ] [Regulation] (GL20/CRAF) Map the security controls of those systems to the GL20 requirements and the CRAF assessment.
- [ ] [Regulation] (GL20) Include supporting infrastructure and processes in scope, not only applications.

## Personal data (PDPO)

- [ ] [Regulation] (PDPO Cap. 486) Document what personal data is collected, where it is stored, and why.
- [ ] [Regulation] (PDPO) Verify controls that keep personal data accurate.
- [ ] [Regulation] (PDPO) Verify protection of personal data in storage and processing.

## Critical infrastructure (CIO)

- [ ] [Regulation] (CIO, in force 01/01/2026) Ask FWD whether the systems you work on fall under critical infrastructure obligations.
- [ ] [Regulation] (CIO) If they do, support the cybersecurity management plan and risk assessment with the inputs FWD requests.

## AML/CFT control checks (reported FWD case not verified)

Treat the items below as prompts for Compliance review, not verified findings against FWD or a clause-by-clause reading of Cap. 615.

- [ ] [Regulation] (Cap. 615) Verify that third-party premium payors are identified and verified in the payment flow.
- [ ] [Regulation] (Cap. 615) Verify that split cash payments are controlled.
- [ ] [Regulation] (Cap. 615) Verify that every suspicious-transaction alert is generated and none is lost by system design.
- [ ] [Regulation] (Cap. 615) Verify that PEP screening data is complete.
- [ ] [Best practice] Write integration tests for payor verification thresholds, split-transaction detection and alert generation, including boundary cases.
- [ ] [Best practice] Add monitoring so alerting cannot fail silently (for example, a test or health check that proves alerts fire).

## Audit trail

- [ ] [Best practice] Log actor, timestamp, before and after state, and approval reason for onboarding, KYC/PEP screening, premium collection, policy changes and payouts.
- [ ] [Best practice] Make audit logs immutable (append-only, no edit or delete by application users).
- [ ] [Regulation] (GL14) Confirm audit records can be provided for IA access.

## Test data / PII

- [ ] [Best practice] Confirm no production PII (HKID, names, payment details) exists in DEV/UAT or on personal machines.
- [ ] [Best practice] Apply data masking or anonymisation to any data used outside production.
- [ ] [Best practice] Confirm application logs contain no raw PII (checked by log review or an automated scan).
- [ ] [Regulation] (PDPO) Treat any leaked PII as a personal data protection issue and report it to FWD.

## Public AI / Shadow IT

- [ ] [Best practice] Do not put FWD source code, DB schemas or business documents into public AI tools without client approval.
- [ ] [Best practice] Keep a list of client-approved tools and share it with the team.
- [ ] [Regulation] (GL14, PDPO) Obtain FWD approval before using any new third-party tool that processes FWD data.
