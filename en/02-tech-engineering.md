# 02. Architecture & Technology (Tech & Engineering)

**Scope:** guidance for engineering teams delivering software for FWD Hong Kong. Section 1 lists verified facts about FWD Group's cloud and AI direction. Section 2 lists engineering best practices inferred from those facts and from the insurance/financial domain. The inferences are logical analysis for peer engineers, not statements published by FWD.

## 1. FACT (verified)

- **Cloud-first strategy with AWS.** FWD Group follows a Cloud-first strategy. In May 2024 it extended its agreement with AWS by 5 years, to run core applications (customer interface, finance, agency).
  Sources: [FWD press release: FWD Group and AWS extend cloud technology collaboration](https://www.fwd.com/en/newsroom/press-releases/FWD-Group-and-AWS-extend-cloud-technology-collaboration-with-five-year-agreement/), [Life Insurance International: FWD cloud collaboration with AWS](https://www.lifeinsuranceinternational.com/news/fwd-cloud-collaboration-aws/)
- **GenAI with Microsoft Azure OpenAI.** In February 2024, FWD Group signed a 4-year agreement with Microsoft to deploy GenAI through Azure OpenAI Service.
  Sources: [FWD press release: FWD Group partners with Microsoft](https://www.fwd.com/en/newsroom/press-releases/FWD-Group-partners-with-Microsoft-to-shape-the-future-of-AI-driven-insurance-experiences/), [Life Insurance International: FWD partnership with Microsoft](https://www.lifeinsuranceinternational.com/news/fwd-partnership-with-microsoft/)

## 2. INFERENCE (best practices for peer engineers)

These points have no direct source link. They follow from the facts above and from the nature of insurance/financial workloads.

- **Cloud-native & FinOps.** Build stateless services, use standard IaC, and provide full observability (metrics, logs, traces). Watch cloud cost drivers such as log volume, cross-AZ traffic and database queries, because a large Cloud-first organisation controls budget closely.
- **Idempotency & Resilience (mandatory).** In insurance and financial processing, a retried failure can easily cause a double charge or a duplicate policy. Every write API involving payment or policy must have an idempotency key, a circuit breaker and explicit timeouts.
- **API contract & zero-downtime.** The ecosystem is multi-channel (agency, broker, bancassurance, digital). Backward compatibility, schema versioning and contract testing before deployment are therefore required.
- **Multilingual & encoding.** The Hong Kong market uses English and Traditional Chinese, plus Simplified Chinese for Mainland customers. The DB, API and PDF generator must use UTF-8 (utf8mb4 for MySQL/MariaDB) so that Cantonese-specific and HKSCS characters do not break.
- **Two-layer governance (Group vs Local).** FWD has a Group function (owns standard architecture, security, cloud) and Local business units (FWD HK owns the business). Technical designs should be aligned with both early, to avoid Local approving a design that the Group Architecture Review Board (ARB) then blocks close to go-live.

## Sources

- [FWD Group and AWS extend cloud technology collaboration with five-year agreement](https://www.fwd.com/en/newsroom/press-releases/FWD-Group-and-AWS-extend-cloud-technology-collaboration-with-five-year-agreement/)
- [Life Insurance International: FWD cloud collaboration with AWS](https://www.lifeinsuranceinternational.com/news/fwd-cloud-collaboration-aws/)
- [FWD Group partners with Microsoft to shape the future of AI-driven insurance experiences](https://www.fwd.com/en/newsroom/press-releases/FWD-Group-partners-with-Microsoft-to-shape-the-future-of-AI-driven-insurance-experiences/)
- [Life Insurance International: FWD partnership with Microsoft](https://www.lifeinsuranceinternational.com/news/fwd-partnership-with-microsoft/)
