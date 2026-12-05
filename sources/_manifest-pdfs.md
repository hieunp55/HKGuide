# PDF download manifest

| url | level | parent | local file | status/size |
|---|---|---|---|---|
| https://www.ia.org.hk/en/legislative_framework/files/GL14.pdf | 1 | (direct PDF, no parent page) | sources\ia.org.hk\GL14.pdf | FAIL: The remote server returned an error: (403) Forbidden. (header '', 0 bytes) |
| https://www.ia.org.hk/en/legislative_framework/files/GL20_Eng.pdf | 1 | (direct PDF, no parent page) | sources\ia.org.hk\GL20_Eng.pdf | FAIL: The remote server returned an error: (403) Forbidden. (header '', 0 bytes) |
| https://www.edb.gov.hk/attachment/en/sch-admin/admin/about-sch/personal-data-ordinace-cap486-note/privacy.pdf | 1 | (direct PDF, no parent page) | sources\edb.gov.hk\privacy.pdf | OK, 79064 bytes, %PDF header |

## IA (ia.org.hk) supplement recheck, 2026-11-30

Plain public GET with a standard browser User-Agent. No challenge solving, spoofing, auth or cookies.

| url tried | result |
|---|---|
| https://www.ia.org.hk/en/legislative_framework/files/GL14.pdf | 403, header `cf-mitigated: challenge` (Cloudflare bot challenge page, ~5.7 KB HTML) |
| https://www.ia.org.hk/en/legislative_framework/files/GL20_Eng.pdf | 403, same challenge |
| https://ia.org.hk/en/legislative_framework/files/GL14.pdf (non-www) | 403 |
| https://ia.org.hk/en/legislative_framework/files/GL20_Eng.pdf (non-www) | 403 |
| https://www.ia.org.hk/ , /en/index.html , /robots.txt | 403 |
| https://www.ia.org.hk/en/legislative_framework/guidelines.html and a second guess listing URL | 403 |

Status: BLOCKED. No IA original was obtained, so nothing under `sources\ia.org.hk\` exists.
- Not verified: PDF signature, text, title, version, publication date of GL14 and GL20.
- Not produced: saved originals, VI rendering, merged VI, EN/VI summaries or checklists. Any such content would have no source text behind it.
- Unknown: whether the current IA filenames or listing URLs differ from the ones above. The listing page could not be read.
- No alternative public copy was found or used. Any third-party or secondary copy must be labelled "alternative evidence, not the IA original".
- Top-level claims that cite GL14/GL20 content must be marked unverified against the IA original. Options: a human downloads both PDFs in a browser and places them in `sources\ia.org.hk\`, or the claims are dropped or rewritten from a labelled secondary source.
