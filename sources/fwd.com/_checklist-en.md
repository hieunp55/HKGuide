# Checklist: engineering implications for a team building for FWD (Group A)

Basis: FWD press releases (AWS, 2024-05-22; Microsoft, 2024-02-26). [From source] = stated in the releases. [Inference] = our reading, to confirm with FWD.

- [ ] 1. Target AWS as the default hosting platform; AWS is FWD's strategic cloud provider and hosts core applications. [From source]
- [ ] 2. Plan integrations with FWD's AWS-hosted core apps (finance, customer interfaces, insurance agent interfaces). [From source]
- [ ] 3. Design cloud-first; do not depend on onsite data centres, which FWD is moving away from. [From source]
- [ ] 4. Treat Azure OpenAI Service as FWD's stated GenAI path; do not plan on other LLM providers without FWD approval. [Inference]
- [ ] 5. For GenAI workloads, use Azure private networking, monitoring and security features that FWD expects to benefit from. [From source]
- [ ] 6. Scope GenAI features to the domains FWD names: acquisition, marketing, channel and agent performance, underwriting, claims, customer service. [From source]
- [ ] 7. Build GenAI in an "efficient, effective and responsible way": add human oversight, logging and model-governance hooks. [Inference]
- [ ] 8. Ask FWD which AWS regions and Azure regions are approved, and whether Hong Kong customer data must stay in Hong Kong (data residency not stated in the releases). [Inference]
- [ ] 9. Ask FWD whether AWS-hosted data may be sent to Azure OpenAI Service (cross-cloud data flow, network path, approval process). [Inference]
- [ ] 10. Check whether the team may use Copilot for Microsoft 365 or must follow FWD's own tooling policy; FWD is an early adopter. [Inference]
- [ ] 11. Reuse existing FWD platforms where relevant (Omne by FWD self-service and claims; centralised finance hub) and ask for interface documentation. [Inference]
- [ ] 12. Confirm with FWD the contract-term assumptions (AWS five-year, Microsoft four-year, announced 2024) before relying on them in long-lived designs. [Inference]
