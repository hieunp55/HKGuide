# Checklist: engineering implications for a team building for FWD (Group B)

Basis: lifeinsuranceinternational.com articles (excerpts) and linked SCMP pages. [From source] = stated in those files. [Inference] = our reading, to confirm with FWD.

- [ ] 1. Target AWS as the hosting platform for core applications (customer, finance, agent interfaces). [From source]
- [ ] 2. Design cloud-first, with no reliance on FWD onsite data centres. [From source]
- [ ] 3. Treat Azure OpenAI Service as the GenAI path FWD has adopted (four-year Microsoft partnership). [From source]
- [ ] 3a. Copilot for Microsoft 365 is named in the partnership (Borden quote) but with no use cases or scope; confirm with FWD whether it affects the team's tooling or data handling. [Inference]
- [ ] 4. Use Azure private networking, monitoring and security features for GenAI workloads. [From source]
- [ ] 5. Do not call OpenAI endpoints directly from Hong Kong: SCMP reports they block Hong Kong IPs, and Azure is the route to OpenAI models such as GPT-4. [From source]
- [ ] 6. Scope GenAI work to FWD's stated domains: acquisition, channel and agent performance, claims, customer service, marketing, underwriting. [From source]
- [ ] 7. Plan integration with existing FWD platforms (Omne by FWD; centralised finance hub) and request interface details. [Inference]
- [ ] 8. Ask FWD about data residency: which regions are approved, and whether Hong Kong data may flow from AWS to Azure OpenAI (not covered in these sources). [Inference]
- [ ] 9. Confirm with FWD whether GenAI providers other than Azure OpenAI are permitted. [Inference]
- [ ] 10. Verify these points against FWD primary sources (see Group A) and FWD's own guidance, since these files are secondary excerpts. [Inference]
- [ ] 11. Do not derive requirements from the IPO/stake-sale and Igloo/Democrance items; they are corporate or unrelated context. [Inference]
