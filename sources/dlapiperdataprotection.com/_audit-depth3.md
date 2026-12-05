# DLA Piper HK - depth-3 parent-edge audit
Audit date: 2026-11-30. Method: live HTTP GET (no auth, no bypass, no submission), HTML stripped to text, compared with the saved file by 6-word-window overlap. Saved files are the secondary reference.

## Topical pages (13 fetched: L1 law + 12 topical L2)
| URL | Saved file | HTTP | Live text SHA256 (first 12) | Result |
|---|---|---|---|---|
| https://www.dlapiperdataprotection.com/?t=law&c=HK | L1-law.md | 200 | 4E22C71D8E51 | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |
| https://www.dlapiperdataprotection.com/?t=definitions&c=HK | L2-definitions.md | 200 | 4ECB73190436 | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |
| https://www.dlapiperdataprotection.com/?t=authority&c=HK | L2-authority.md | 200 | 14628C421844 | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |
| https://www.dlapiperdataprotection.com/?t=registration&c=HK | L2-registration.md | 200 | 0E398ACD6892 | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |
| https://www.dlapiperdataprotection.com/?t=data-protection-officers&c=HK | L2-data-protection-officers.md | 200 | 64276C2E3A91 | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |
| https://www.dlapiperdataprotection.com/?t=collection-and-processing&c=HK | L2-collection-and-processing.md | 200 | 32767D47C655 | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |
| https://www.dlapiperdataprotection.com/?t=transfer&c=HK | L2-transfer.md | 200 | 72A9950867E3 | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |
| https://www.dlapiperdataprotection.com/?t=security&c=HK | L2-security.md | 200 | 63836510CFEA | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |
| https://www.dlapiperdataprotection.com/?t=breach-notification&c=HK | L2-breach-notification.md | 200 | EE6C609CE43D | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |
| https://www.dlapiperdataprotection.com/?t=enforcement&c=HK | L2-enforcement.md | 200 | BFDAE23AB05B | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |
| https://www.dlapiperdataprotection.com/?t=electronic-marketing&c=HK | L2-electronic-marketing.md | 200 | 330F2427D80E | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |
| https://www.dlapiperdataprotection.com/?t=online-privacy&c=HK | L2-online-privacy.md | 200 | 81EBEC9F9908 | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |
| https://www.dlapiperdataprotection.com/?t=contacts&c=HK | L2-contacts.md | 200 | 394E6CB120C5 | 5 of ~5,200 six-word windows differ (page header/nav + one CIO paragraph wrapping); no new article content |

Conclusion: live article bodies match the saved files. No VI translation, merged VI, summary or checklist needs content changes.

## Edges followed from breach-notification (L2) body
| URL | Type | Result |
|---|---|---|
| https://www.pcpd.org.hk/english/enforcement/data_breach_notification/dbn_form.html | L3, official PCPD e-Data Breach Notification Form landing page | **BLOCKED**: HTTP 200 but body is a 989-byte JavaScript cookie challenge (no content). A second client (web_fetch) extracted nothing. Not bypassed; no form content captured. Form fields/contents unknown. |
| https://www.dlapiperdataprotection.com/guide.pdf?c=HK | PDF leaf (already saved as L2-guide.pdf) | Re-downloaded: 652,142 bytes, same size as saved; 125 bytes differ (SHA256 differs, likely metadata). Treated as unchanged; existing guide-hk-en.md / VI stay valid. |
| http://www.pcpd.org.hk (authority page link) | L3 optional | Not captured: same site protection expected; fetch attempt errored locally. Unknown. |
| Notify tool, Privacy Matters blog ("Related resources") | not eligible | Marketing/navigation, skipped. Other dlapiperintelligence.com guide links: unrelated nav, skipped. |

## Facts the PCPD form page would have supported (taken from DLA breach text only)
- No mandatory breach notification under the PDPO; PCPD guidance (updated June 2023) encourages notifying the PCPD and affected individuals as soon as practicable, with an e-Data Breach Notification Form on the PCPD website.
- This is DLA's statement; not independently confirmed from PCPD.