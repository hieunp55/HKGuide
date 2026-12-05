# 02. Tech & Engineering Checklist (FWD Hong Kong delivery)

Tags: **[Fact-driven]** = follows from a verified fact in [02-tech-engineering.md](02-tech-engineering.md). **[Best practice]** = inferred engineering practice.

## Cloud-native & FinOps

- [ ] Services are stateless: no session or business state is held in instance memory or local disk. [Best practice]
- [ ] All infrastructure is defined as code (IaC) and deployed from version control, with no manual console changes. [Best practice]
- [ ] Each service emits metrics, logs and traces, and dashboards exist for them. [Best practice]
- [ ] Log volume is reviewed (levels, no noisy debug in production) and has an owner. [Best practice]
- [ ] Cross-AZ traffic is reviewed in the design and cost-estimated. [Best practice]
- [ ] Expensive database queries are identified and reviewed for cloud cost impact. [Best practice]
- [ ] The design is cloud-native and fits a Cloud-first organisation that runs core applications on AWS. [Fact-driven]

## Idempotency & Resilience

- [ ] Every payment and policy write API accepts an idempotency key. [Best practice]
- [ ] A retried request with the same key returns the original result and never creates a second charge or duplicate policy; this is covered by a test. [Best practice]
- [ ] Every outbound call has an explicit timeout. [Best practice]
- [ ] Every outbound dependency call is wrapped by a circuit breaker. [Best practice]

## API contract & zero-downtime

- [ ] API changes are backward compatible for all channels (agency, broker, bancassurance, digital). [Best practice]
- [ ] API schemas are versioned and the version is visible in the contract. [Best practice]
- [ ] Contract tests run in the pipeline and must pass before deployment. [Best practice]

## Multilingual & encoding

- [ ] Database, API and PDF generator use UTF-8 end to end (utf8mb4 for MySQL/MariaDB). [Best practice]
- [ ] Tests cover English, Traditional Chinese and Simplified Chinese content through DB, API and PDF output. [Best practice]
- [ ] Tests include Cantonese-specific and HKSCS characters and confirm none are corrupted or replaced. [Best practice]

## Governance Group vs Local / ARB

- [ ] The technical design is shared early with both Group (architecture, security, cloud) and the Local FWD HK business owner. [Best practice]
- [ ] Group Architecture Review Board (ARB) review is scheduled early, not close to go-live. [Best practice]
- [ ] Local business approval and Group ARB approval are both recorded before go-live. [Best practice]

## Platform alignment AWS & Azure OpenAI

- [ ] Core application components (customer interface, finance, agency) target AWS, consistent with FWD Group's 5-year AWS agreement of May 2024. [Fact-driven]
- [ ] Any GenAI feature uses Azure OpenAI Service, consistent with FWD Group's 4-year Microsoft agreement of February 2024. [Fact-driven]
- [ ] Any deviation from AWS or Azure OpenAI is raised with Group architecture before design is finalised. [Best practice]
