# 01. Legal, Security & Compliance

## Intro and scope

This document covers legal, security and compliance topics for an engineering team working with FWD Hong Kong as a vendor. Sections 1, 2 and 5 record claims from the supplied brief, not independent findings. The IA PDFs and both enforcement articles could not be retrieved. The date, amount and alleged deficiencies in section 5 are unconfirmed. Sections 3 and 4 reference the available privacy materials. Engineering recommendations below are not regulatory text.

## Source claims and verification status

### 1. Outsourcing governance (GL14)

Insurers licensed in Hong Kong must comply with the Insurance Authority (IA) Guideline on Outsourcing (GL14). It requires:

- tight control over service providers;
- management of subcontractors;
- a contingency plan;
- IA audit access to the relevant records and data.

Source: [IA GL14](https://www.ia.org.hk/en/legislative_framework/files/GL14.pdf)

### 2. Cybersecurity (GL20 and CRAF)

Systems, infrastructure (on-premises and cloud) and processes that support insurance business in Hong Kong are governed by the Guideline on Cybersecurity (GL20) and the Cyber Resilience Assessment Framework (CRAF).

Source: [IA GL20](https://www.ia.org.hk/en/legislative_framework/files/GL20_Eng.pdf)

### 3. Personal data protection (PDPO)

Collection, storage, accuracy and protection of personally identifiable data are governed by the Personal Data (Privacy) Ordinance (Cap. 486), supervised by the PCPD.

Sources:
- [DLA Piper Data Protection: Hong Kong](https://www.dlapiperdataprotection.com/?t=law&c=HK)
- [EDB note on the PDPO (Cap. 486)](https://www.edb.gov.hk/attachment/en/sch-admin/admin/about-sch/personal-data-ordinace-cap486-note/privacy.pdf)

### 4. Critical infrastructure (CIO)

The Protection of Critical Infrastructures (Computer Systems) Ordinance (CIO) has been fully in force since 01/01/2026. It imposes obligations on organisations operating critical infrastructure in Hong Kong: cybersecurity management plans and risk assessments.

Source: [DLA Piper Data Protection: Hong Kong](https://www.dlapiperdataprotection.com/?t=law&c=HK)

### 5. AML/CFT enforcement spotlight at FWD (09/2026)

The supplied brief alleges that on 24/09/2026 the IA fined FWD Life Insurance Company (Bermuda) Limited HKD 19.5 million under the Anti-Money Laundering and Counter-Terrorist Financing Ordinance (Cap. 615). The fine covered four groups of deficiencies:

1. verification of third-party premium payors;
2. control of split cash payments;
3. a system design flaw that missed more than 100 suspicious-transaction alerts;
4. gaps in PEP (Politically Exposed Persons) screening data.

Sources:
- [DLA Piper: Hong Kong Insurance Authority enforcement in 2026](https://www.dlapiper.com/en/insights/publications/2026/10/hong-kong-insurance-authority-enforcement-in-2026)
- [Insurance Business: Hong Kong AML fine puts broker and insurer controls under scrutiny](https://www.insurancebusinessmag.com/asia/news/life-insurance/hong-kong-aml-fine-puts-broker-and-insurer-controls-under-scrutiny-591045.aspx)

## INFERENCE (best practices)

These are recommendations for working with FWD HK. They are not quoted from the sources.

### 1. Immutable audit trail

Every critical business flow must log who acted, when, the before and after state, and the approval reason. Flows include onboarding, KYC/PEP screening, premium collection, policy changes and payouts. This supports IA inspections.

### 2. Tighter testing of AML and payment flows

Regardless of the unverified case, review the rules for payor verification thresholds, split-transaction detection and alert generation. Write integration tests for boundary cases. Make sure alerting cannot fail silently.

### 3. No real data in non-production

Never copy production PII (HKID, names, payment details) to DEV/UAT or personal machines. Apply data masking or anonymisation. Do not write raw PII to application logs.

### 4. No Shadow IT or public AI

Do not put FWD source code, DB schemas or business documents into public AI tools the client has not approved. Doing so risks breaching the third-party controls under GL14 and the data protection requirements under the PDPO.

## Sources

- [IA GL14 Guideline on Outsourcing](https://www.ia.org.hk/en/legislative_framework/files/GL14.pdf)
- [IA GL20 Guideline on Cybersecurity](https://www.ia.org.hk/en/legislative_framework/files/GL20_Eng.pdf)
- [DLA Piper Data Protection: Hong Kong](https://www.dlapiperdataprotection.com/?t=law&c=HK)
- [EDB note on the PDPO (Cap. 486)](https://www.edb.gov.hk/attachment/en/sch-admin/admin/about-sch/personal-data-ordinace-cap486-note/privacy.pdf)
- [DLA Piper: Hong Kong Insurance Authority enforcement in 2026](https://www.dlapiper.com/en/insights/publications/2026/10/hong-kong-insurance-authority-enforcement-in-2026)
- [Insurance Business: Hong Kong AML fine puts broker and insurer controls under scrutiny](https://www.insurancebusinessmag.com/asia/news/life-insurance/hong-kong-aml-fine-puts-broker-and-insurer-controls-under-scrutiny-591045.aspx)
