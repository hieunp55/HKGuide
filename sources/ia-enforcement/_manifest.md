# Manifest: ia-enforcement (official IA corroboration of FWD Bermuda fine)

url | level | parent | origin | attempts | status
https://www.ia.org.hk/en/infocenter/press_releases/index.html | 1 | - | guessed official press-release index | web_fetch 1 + Invoke-WebRequest 1 (2026-11-30) | BLOCKED: HTTP 403
https://www.ia.org.hk/en/infocenter/disciplinary_action.html | 1 | - | guessed disciplinary register URL | Invoke-WebRequest 1 | BLOCKED: HTTP 403 (URL unverified)
https://www.ia.org.hk/en/infocenter/disciplinary_actions.html | 1 | - | guessed variant | Invoke-WebRequest 1 | BLOCKED: HTTP 403 (URL unverified)
https://www.ia.org.hk/en/infocenter/press_releases/20260101.html | 1 | - | guessed press-release pattern | Invoke-WebRequest 1 | BLOCKED: HTTP 403 (URL unverified)

Earlier IA PDFs GL14 and GL20 also 403 (see ../_manifest-pdfs.md).
Evidence for/against amount, date, or the four findings: NONE obtained. Nothing inferred from titles or errors.
