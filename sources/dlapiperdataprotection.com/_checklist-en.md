# Checklist: Hong Kong PDPO (Cap. 486) for engineering/vendor teams building insurance systems for FWD Hong Kong

Basis: DLA Piper "Data Protection Laws of the World", Hong Kong, SAR (https://www.dlapiperdataprotection.com/?c=HK). Sources are cited per item by page name or provision. Items marked "non-binding" come from PCPD guidance, not statute. Not legal advice; confirm with FWD HK Legal/Compliance.

## A. Collection & notice
- [ ] A1. Collect personal data only for a lawful purpose directly related to a function or activity of FWD HK; record the purpose for each data element (Collection and processing).
- [ ] A2. Confirm each collected field is necessary for or directly related to that purpose and is adequate but not excessive; remove surplus fields from forms, APIs and schemas (Collection and processing).
- [ ] A3. Show collection notices on or before collection stating whether supply is obligatory or voluntary and the consequence of not supplying (Collection and processing).
- [ ] A4. Make the notice state the purposes of use and the classes of persons to whom the data may be transferred, including affiliates (Collection and processing; Transfer).
- [ ] A5. Make the notice state the right to request access and correction, plus the name or job title and address of the person who receives such requests (Collection and processing).
- [ ] A6. For web and mobile collection, give the same notice online, disclose cookies that collect personal data, and explain whether and how refusing cookies affects functionality (Online privacy).

## B. Use & consent
- [ ] B1. Restrict collection, use and transfer to the purposes notified at collection unless a statutory exemption applies; enforce this in data-access and reporting design (Collection and processing).
- [ ] B2. Obtain the data subject's prescribed consent before any new use or transfer purpose; build consent capture, versioning and audit trail (Collection and processing).
- [ ] B3. Treat any data relating directly or indirectly to a living individual, from which identity is practicably ascertainable, as personal data in design reviews (Definitions).
- [ ] B4. Apply higher protection to more sensitive data such as biometrics, although the Ordinance has no separate sensitive-data category (non-binding PCPD guidance; Definitions).
- [ ] B5. Run privacy impact assessments ("Ethical Data Impact Assessments") for new systems, and follow the PCPD AI Model Framework for AI features (Collection and processing; PCPD framework Oct 2018, AI Model Framework June 2024).

## C. Accuracy & retention
- [ ] C1. Take all practicable steps to keep personal data accurate: validation, correction workflows, sync between systems (Collection and processing).
- [ ] C2. Define retention periods per data category and implement deletion or anonymization so data is not kept longer than necessary for the purposes, including directly related purposes (Collection and processing).
- [ ] C3. Keep personal data policies and practices documented and generally available (e.g. a published privacy policy) (Collection and processing).
- [ ] C4. Prepare a published retention schedule now, as a retention policy requirement was proposed (January 2020 Consultation Paper) (Security).

## D. Security
- [ ] D1. Implement all practical steps to protect personal data against unauthorized or accidental access, processing, erasure, loss or use (Security).
- [ ] D2. Size controls to the nature of the data and the harm a breach or leak could cause (risk-based classification of insurance, health and ID data) (Security).
- [ ] D3. Check whether FWD HK or any hosted service falls under the Protection of Critical Infrastructures (Computer Systems) Ordinance, in force 1 January 2026, which requires a cybersecurity management plan and security risk assessments for designated operators (Law).

## E. Transfer & cross-border
- [ ] E1. Do not transfer personal data to any third party, including affiliates, unless the data subject was told on or before collection that it may be transferred and the classes of recipients (Transfer).
- [ ] E2. Maintain an inventory of all recipient classes (reinsurers, brokers, group companies, vendors) and check the collection notice covers each (Transfer).
- [ ] E3. Record that section 33 cross-border restrictions are not in force, so there is currently no statutory restriction on transfers outside Hong Kong; re-check at each release (Transfer).
- [ ] E4. Design to the section 33 conditions as best practice (non-binding): white-listed jurisdiction, separate voluntary data subject consent, or enforceable transfer agreement (Transfer; section 33).
- [ ] E5. Sign the PCPD recommended model contractual clauses (RMCs) with each overseas recipient before any overseas transfer, including offshore hosting and support access (Transfer).
- [ ] E6. For Greater Bay Area flows, assess the voluntary GBA Standard Contract, which applies to all sectors since November 2024 (Transfer).
- [ ] E7. Track commencement of section 33, which would significantly affect outsourcing, intragroup sharing and overseas reporting (Transfer).

## F. Data processors / outsourcing
- [ ] F1. In every vendor contract, require measures preventing unauthorized or accidental access, processing, erasure or loss of use of the data (Security).
- [ ] F2. Require the processor not to retain personal data longer than necessary; include return or deletion at termination and evidence of deletion (Security).
- [ ] F3. Keep accountability with FWD HK as the data user: the Ordinance does not yet regulate processors directly, but direct regulation has been proposed, so flow down obligations contractually (Collection and processing; Security).

## G. Direct marketing
- [ ] G1. For FWD HK's own direct marketing, obtain prior consent and give notice of: intent to use for direct marketing, no use without consent, kinds of data, classes of marketing subjects, and a free response channel (Electronic marketing).
- [ ] G2. If consent is given orally, send written confirmation of the consent particulars to the data subject (Electronic marketing).
- [ ] G3. Before sharing data with a group company or third party for their direct marketing (including list sales), obtain prior written consent and give the required notice, including whether the provision is for gain, kinds of data and classes of recipients (Electronic marketing).
- [ ] G4. Tell data subjects at first direct marketing use that they can opt out at any time free of charge (Electronic marketing).
- [ ] G5. Include an unsubscribe function in marketing messages, not only the first (common practice) (Electronic marketing).
- [ ] G6. Store consent status, channel and date per customer and enforce suppression in campaign tools (Electronic marketing).
- [ ] G7. Check the Do-Not-Call registers (fax, short messages, pre-recorded telephone messages) under the Unsolicited Electronic Messages Ordinance (Cap. 593) before such sends; person-to-person calls are outside that framework (Electronic marketing).

## H. Breach handling
- [ ] H1. Maintain a data breach response plan following the PCPD steps in order: gather essential information, contain, assess risk of harm, consider notifications, document (non-binding; Breach notification).
- [ ] H2. Define "data breach" internally as a suspected breach of data security exposing data to unauthorized or accidental access, processing, erasure, loss or use, so suspected incidents are escalated (non-binding; Breach notification).
- [ ] H3. Decide notification to the PCPD and affected data subjects as soon as practicable, especially where real risk of harm exists, although notification is not currently mandatory (non-binding, June 2023; Breach notification).
- [ ] H4. Prepare to use the PCPD e-Data Breach Notification Form, with a pre-filled template for the required facts (Breach notification).
- [ ] H5. Design logging and tooling so a prescribed-period notification could be met, as mandatory breach notification is a proposed amendment (Breach notification).

## I. Data access & correction requests
- [ ] I1. Build a process and system support to receive, track and fulfil data subject access and correction requests, routed to the contact named in the collection notice (Collection and processing).
- [ ] I2. Confirm response timelines and fees with FWD HK Legal; the source pages do not state them (gap in Collection and processing).

## J. Enforcement risk
- [ ] J1. Treat PCPD enforcement notices as binding: non-compliance is a criminal offense (fine up to HK$50,000, up to two years' imprisonment, HK$1,000 per day continuing) (Enforcement).
- [ ] J2. Treat direct marketing breaches as directly punishable offences (fine up to HK$1 million, up to five years) (Enforcement; Electronic marketing).
- [ ] J3. Prevent disclosure of personal data without consent, including by staff and vendors: it is an offence (up to HK$1 million and five years where harm results), with PCPD investigation and cessation-notice powers, including outside Hong Kong (Enforcement; doxxing).
- [ ] J4. Assume civil compensation claims by data subjects are possible and the PCPD runs an assistance scheme; keep records to defend processing (Enforcement).
- [ ] J5. Be ready for PCPD compliance checks and published investigation reports; keep evidence of compliance and a route to appeal to the Administrative Appeals Board (Enforcement).

## K. Governance (registration, DPO)
- [ ] K1. Note there is currently no registration requirement, but insurance is a proposed first-phase sector under the Data User Return Scheme (DURS); monitor developments (Registration).
- [ ] K2. Designate a person responsible for PDPO compliance and a privacy management program per PCPD best practice; this is not legally required (non-binding; Data protection officers).
