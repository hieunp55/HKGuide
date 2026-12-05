# Crawl manifest: fwd.com press releases (AWS, Microsoft seeds)

Crawled: 2026-11-30. Max depth 3, cap 40 pages. Pages saved: 2.

Method: fwd.com pages are Next.js client-rendered, so web_fetch returned no readable text. Content was taken from the `__NEXT_DATA__` JSON in the raw HTML (Invoke-WebRequest), using the ArticleBlock (press release body) and the "Recent news releases" card list (related press releases). Header, footer and navigation were ignored.

| url | level | parent | file | status |
|---|---|---|---|---|
| https://www.fwd.com/en/newsroom/press-releases/FWD-Group-and-AWS-extend-cloud-technology-collaboration-with-five-year-agreement/ | 1 | (seed) | L1-fwd-aws-cloud-five-year-agreement.md | saved |
| https://www.fwd.com/en/newsroom/press-releases/FWD-Group-partners-with-Microsoft-to-shape-the-future-of-AI-driven-insurance-experiences/ | 1 | (seed) | L1-fwd-microsoft-ai-partnership.md | saved; also listed as a related release on the AWS seed (saved once) |
| https://www.fwd.com | 2 | both seeds (body link "www.fwd.com" in About FWD Group) | - | skipped: home page, not a press release |
| https://www.fwd.com/en/newsroom/press-releases/Dr-Sarah-Salvilla-to-lead-new-FWD-HealthyMe-business/ | 2 | AWS seed (related) | - | checked, skipped: leadership appointment, not technology/cloud/AI |
| 19 other related releases (financial results, appointments, ratings, bancassurance, community, listing) | 2 | both seeds (related) | - | skipped by title: not technology/cloud/AI/digital |

Notes:
- Neither press release body contains external links (no aws.amazon.com or microsoft.com news links), so no external level-2 pages exist.
- No level-2 page qualified, so level 3 was empty.
- No PDFs were linked.
