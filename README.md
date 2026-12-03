# ADA Title II & PDF/UA-1 Public Document Auditor

[![Official MCP Registry — PDF/UA](https://img.shields.io/badge/MCP_Registry-wcag--pdf--ua--section--508-1d4ed8)](https://registry.modelcontextprotocol.io/v0.1/servers?search=pdf-ua)
[![Official MCP Registry — 28 CFR 35 Exceptions](https://img.shields.io/badge/MCP_Registry-28--cfr--35--undue--burden-1e3a8a)](https://registry.modelcontextprotocol.io/v0.1/servers?search=28-cfr-35-undue-burden-archived-pdf)
[![Official MCP Registry — EU EAA / EN 301 549](https://img.shields.io/badge/MCP_Registry-eaa--en--301--549-1e40af)](https://registry.modelcontextprotocol.io/v0.1/servers?search=en-301-549)
[![Chrome Web Store — SignalClip](https://img.shields.io/badge/Chrome_Web_Store-SignalClip_v1.0.1-d97706)](https://chromewebstore.google.com/detail/gmoeoooobgmecpnikopanmilbebjdphf)
[![Chrome Web Store — ContextGuard](https://img.shields.io/badge/Chrome_Web_Store-ContextGuard_v1.0.0-0f172a)](https://chromewebstore.google.com/detail/chdlakehgngdamohjclpefafedagegom)
[![Free Budget Estimator](https://img.shields.io/badge/Free_Calculator-ADA_Title_II_PDF_Estimator-0b1220)](https://secondforeman.com/bidradar/ada-title-ii-pdf-estimator/)
[![Verified on TrustMRR](https://img.shields.io/badge/TrustMRR-Stripe_Verified-059669)](https://trustmrr.com/startup/second-foreman-llc)

Audit public websites, municipal `/DocumentCenter` repositories, board packet archives, and direct PDF URLs for **ISO 14289-1 (PDF/UA-1)**, **EN 301 549 Clause 10**, and **WCAG 2.1 / 2.2 AA** accessibility conformance in seconds.

Designed for state and local governments, transit authorities, housing authorities, school districts, universities, EU/UK digital services, legal compliance teams, and accessibility consultants preparing for the **DOJ ADA Title II Web & Mobile Rule** and the **European Accessibility Act (`Directive (EU) 2019/882`)**.

> **Run Instantly in Your Browser (Zero File Upload) or Remediate a Failing PDF in 24 Hours:**
> - **[Zero-Upload PDF/UA-1 File Inspector](https://secondforeman.com/bidradar/pdf-ua-file-inspector/)** · **[Fillable AcroForm & VPAT 2.5 Auditor](https://secondforeman.com/bidradar/vpat-acroform-auditor/)** · **[Texas DIR PDAA, VADSIR & State Scorer](https://secondforeman.com/bidradar/state-procurement-pdaa-vadsir-scorer/)** · **[DOJ 28 CFR § 35.201 & § 35.204 Worksheet](https://secondforeman.com/bidradar/ada-title-ii-exceptions-undue-burden-worksheet/)**
> - **Done-For-You 0-Failure `veraPDF 1.30.4` Remediation (Stripe / Gov P-Card / Net-30 PO):** [**$99 24-Hour Single-PDF Remediation (`<= 50` pages)**](https://secondforeman.com/api/checkout?plan=pdf99&from=cli) · [**$2,500 Agency P-Card Block (`1,650` pages · `UEI: U4BYU2ELNVW1` / `CAGE: 280W0`) & Free Page-1 Proof**](https://secondforeman.com/ada-remediation/#pricing)
> - **Instant Self-Serve Pro Pass (Stripe):** [**$19 30-Day One-Time Pass (`No Auto-Renewal`)**](https://secondforeman.com/api/checkout?plan=pass30&from=cli) · [**Monthly Pro (`$29/mo`)**](https://secondforeman.com/api/checkout?plan=monthly&from=cli) · [**Founding Annual Suite (`$149/yr`)**](https://secondforeman.com/api/checkout?plan=annual&from=cli) — *billed via **Second Foreman Pro**; one instant `SC1.` key unlocks 500-PDF batch CSVs, automated VPAT 2.5 / PDAA / Annex V `.md`+`.csv` exports, `608Pass`, `BidRadar`, `ContextGuard` & `SignalClip`.*

---

## What It Checks on Every Discovered PDF

The auditor crawls same-domain HTML pages (prioritizing `/DocumentCenter`, `/AgendaCenter`, `/ArchiveCenter`, forms, agendas, and ADA pages), downloads every discovered `.pdf` or document endpoint, and evaluates each PDF with `pypdf`:

| Output Field | Standard Reference | What It Measures |
| --- | --- | --- |
| `structTreeRoot` | ISO 14289-1 §7.1 / WCAG 1.3.1 | Presence of a PDF logical tag structure tree (`/StructTreeRoot`) |
| `marked` | ISO 14289-1 §7.1 | `/MarkInfo << /Marked true >>` tagged-PDF indicator |
| `lang` | WCAG 3.1.1 / ISO 14289-1 §7.2 | Document primary BCP-47 language tag (`/Lang`, e.g. `en-US`) |
| `title` | WCAG 2.4.2 / ISO 14289-1 §7.1 | Meaningful document title (`dc:title` / Info `/Title`), flagging raw Word/filename prefixes |
| `displayDocTitle` | ISO 14289-1 §7.1 | `/ViewerPreferences << /DisplayDocTitle true >>` |
| `pdfUaXmp` | ISO 14289-1 §5 | XMP `pdfuaid:part=1` conformance identifier (`http://www.aiim.org/pdfua/ns/id/`) |
| `pageCount` | — | Total page count |
| `scannedImagePages` | WCAG 1.4.5 | Pages containing raster page images with <25 extracted text characters (missing OCR) |
| `missingAltFigures` | WCAG 1.1.1 / ISO 14289-1 §7.3 | `/Figure` tags lacking `/Alt` or `/ActualText` (or untagged raster images >= 32x32 px) |
| `tableCount` / `tableHeaderCount` | WCAG 1.3.1 / ISO 14289-1 §7.5 | Count of `/Table` structures and `/TH` header cells |
| `formFieldCount` / `missingTooltips` | WCAG 4.1.2 / ISO 14289-1 §7.18 | Interactive AcroForm/Widget fields and fields missing `/TU` accessible tooltips |
| `passScore` | 0–100 | Weighted ISO 14289-1 / WCAG 2.1 AA readiness score |
| `severity` | `PASS` / `LOW` / `MEDIUM` / `HIGH` / `CRITICAL` | Compliance triage classification |
| `remediationEstimateUsd` | Fixed-Fee Schedule | Estimated remediation cost using Second Foreman LLC published unit rates |

---

## Input Example

```json
{
  "startUrls": [
    "https://stillwaterok.gov/DocumentCenter/View/528/Americans-with-Disability-Act-Accessibility-Informational-Guide-PDF",
    "https://secondforeman.com/samples/pdf-remediation/Notice-of-Public-Hearing-2027-Annual-Plan-remediated.pdf"
  ],
  "maxPages": 25,
  "maxPdfs": 50,
  "timeoutSecs": 15
}
```

You can pass either direct PDF URLs, municipal `/DocumentCenter` URLs, or a root website URL (e.g. `https://yourcity.gov`) to crawl up to `maxPages` same-domain HTML pages and audit up to `maxPdfs` unique PDFs.

---

## Output Example

Each audited PDF is pushed as an item to the default Dataset, and an aggregate `SUMMARY` JSON record is saved to the default Key-Value Store:

```json
{
  "url": "https://secondforeman.com/samples/pdf-remediation/Notice-of-Public-Hearing-2027-Annual-Plan-remediated.pdf",
  "filename": "Notice-of-Public-Hearing-2027-Annual-Plan-remediated.pdf",
  "structTreeRoot": true,
  "marked": true,
  "lang": "en-US",
  "title": "Notice of Public Hearing: Significant Amendment to the 2027 Annual Plan and CFP Five-Year Action Plan 2026-2030",
  "displayDocTitle": true,
  "pdfUaXmp": true,
  "pageCount": 1,
  "scannedImagePages": 0,
  "missingAltFigures": 0,
  "tableCount": 0,
  "tableHeaderCount": 0,
  "formFieldCount": 0,
  "missingTooltips": 0,
  "passScore": 100,
  "severity": "PASS",
  "status": "PASS",
  "remediationEstimateUsd": 0.0,
  "issues": [],
  "remediationUrl": "https://secondforeman.com/pdf-remediation/",
  "pdfInspectorUrl": "https://secondforeman.com/bidradar/pdf-ua-file-inspector/",
  "vpatAuditorUrl": "https://secondforeman.com/bidradar/vpat-acroform-auditor/",
  "eaaAuditorUrl": "https://secondforeman.com/bidradar/eaa-en-301-549-auditor/",
  "adaExceptionsWorksheetUrl": "https://secondforeman.com/bidradar/ada-title-ii-exceptions-undue-burden-worksheet/",
  "stateProcurementScorerUrl": "https://secondforeman.com/bidradar/state-procurement-pdaa-vadsir-scorer/"
}
```

---

## Zero-Install Model Context Protocol (`MCP`) Server & Interactive Budget Estimator

Connect any MCP client directly to Second Foreman LLC's hosted Streamable HTTP server (`v1.8.1` — `30` active servers incl. **[`io.github.oneandroid-max/texas-dir-pdaa-state-vpat`](https://registry.modelcontextprotocol.io/v0.1/servers?search=texas-dir-pdaa-state-vpat)**, **[`io.github.oneandroid-max/28-cfr-35-undue-burden-archived-pdf`](https://registry.modelcontextprotocol.io/v0.1/servers?search=28-cfr-35-undue-burden-archived-pdf)**, **[`io.github.oneandroid-max/eaa-en-301-549-accessibility`](https://registry.modelcontextprotocol.io/v0.1/servers?search=en-301-549)**, **[`io.github.oneandroid-max/wcag-pdf-ua-section-508`](https://registry.modelcontextprotocol.io/v0.1/servers?search=pdf-ua)**, **[`io.github.oneandroid-max/ada-title-ii-pdf-inspector`](https://registry.modelcontextprotocol.io/v0.1/servers?search=ada-title-ii)**, & **[`io.github.oneandroid-max/acroform-pdf-form-accessibility`](https://registry.modelcontextprotocol.io/v0.1/servers?search=acroform)** on the Official MCP Registry) to run read-only Texas DIR `1 TAC Ch. 206 & 213` PDAA/VADSIR, WaTech `USER-01` (`WCAG 2.2 AA`), & Virginia `HB2541` state procurement scoring (`ada_score_state_procurement_pdaa`), DOJ `28 CFR §§ 35.104, 35.201(a)–(e), 35.204 & 35.205` archived-PDF exception & undue-burden triage (`ada_triage_28cfr35_exceptions`), EU EAA & `EN 301 549` (`v3.2.1` & `v4.1.1`) Clause 9/10 + Annex V audits (`ada_audit_eaa_en301549`), fillable PDF `/AcroForm` + `14`-criterion VPAT 2.5 technical drafts (`ada_inspect_acroform_and_vpat`), binary PDF conformance checks (`ada_inspect_public_pdf_ua`), `WCAG 2.2 AA` + linked-PDF webpage audits (`ada_audit_public_webpage`), and `28 CFR Part 35` remediation budget estimates (`ada_estimate_pdf_ua_remediation`) with zero setup:

```json
{
  "mcpServers": {
    "secondforeman-wcag-pdf-ua": {
      "type": "streamable-http",
      "url": "https://secondforeman.com/api/mcp"
    }
  }
}
```

- **State IT Procurement Accessibility, Texas DIR `1 TAC Ch. 206 & 213` PDAA/VADSIR, Washington `WaTech USER-01` (`WCAG 2.2 AA`) & Virginia `HB2541` Vendor Scorer (`.md`/`.csv` Pro Export · [TX DIR PDAA Guide](https://secondforeman.com/bidradar/guides/texas-dir-pdaa-vadsir-1-tac-213-guide/) · [WA USER-01 Guide](https://secondforeman.com/bidradar/guides/washington-watech-user-01-wcag-2-2-guide/) · [VA HB2541 Guide](https://secondforeman.com/bidradar/guides/virginia-hb2541-it-access-act-vendor-guide/)):** [https://secondforeman.com/bidradar/state-procurement-pdaa-vadsir-scorer/](https://secondforeman.com/bidradar/state-procurement-pdaa-vadsir-scorer/)
- **DOJ ADA Title II Subpart H (`28 CFR §§ 35.104, 35.201(a)–(e), 35.204 & 35.205`) Archived PDF Exceptions & Undue-Burden Operational Triage Worksheet (`.md`/`.csv` Pro Export · [28 CFR 35.201/35.204 Technical Guide](https://secondforeman.com/bidradar/guides/28-cfr-35-201-exceptions-35-204-undue-burden-guide/)):** [https://secondforeman.com/bidradar/ada-title-ii-exceptions-undue-burden-worksheet/](https://secondforeman.com/bidradar/ada-title-ii-exceptions-undue-burden-worksheet/)
- **Zero-Upload European Accessibility Act (EAA) & `EN 301 549` (`v3.2.1` & `v4.1.1`) Web + PDF Readiness Auditor (`16`-Clause Annex V `.md`/`.csv` Pro Export · [Clause 10 Guide](https://secondforeman.com/bidradar/guides/en-301-549-v4-1-1-pdf-clause-10-audit/)):** [https://secondforeman.com/bidradar/eaa-en-301-549-auditor/](https://secondforeman.com/bidradar/eaa-en-301-549-auditor/)
- **Zero-Upload Fillable PDF AcroForm, XFA Lockout & VPAT 2.5 Readiness Auditor (`14`-Criterion `.md`/`.csv` Pro Export):** [https://secondforeman.com/bidradar/vpat-acroform-auditor/](https://secondforeman.com/bidradar/vpat-acroform-auditor/)
- **Zero-Upload Browser & Remote ISO 14289-1 (`PDF/UA-1`) File Inspector (`500`-PDF Pro Batch CSV):** [https://secondforeman.com/bidradar/pdf-ua-file-inspector/](https://secondforeman.com/bidradar/pdf-ua-file-inspector/)
- **Live ADA Title II Website & Linked-PDF Exposure Scanner (Instant HTTPS Check):** [https://secondforeman.com/bidradar/ada-website-pdf-scanner/](https://secondforeman.com/bidradar/ada-website-pdf-scanner/)
- **Free Interactive DOJ 28 CFR Part 35 ADA Title II PDF Budget Estimator:** [https://secondforeman.com/bidradar/ada-title-ii-pdf-estimator/](https://secondforeman.com/bidradar/ada-title-ii-pdf-estimator/)
- **Stripe-Verified Publisher Profile (`TrustMRR`):** [https://trustmrr.com/startup/second-foreman-llc](https://trustmrr.com/startup/second-foreman-llc)
- **Glama Verified MCP Listing:** [https://glama.ai/mcp/servers/oneandroid-max/contextguard-mcp](https://glama.ai/mcp/servers/oneandroid-max/contextguard-mcp)

---

## Need Failing PDFs Remediated to 0-Failure veraPDF PDF/UA-1?

- **$99 24-Hour Single-PDF Remediation (`<= 50` pages)**: [Order Turnkey 24h `PDF/UA-1` Remediation (`$99` One-Time Stripe / P-Card)](https://secondforeman.com/api/checkout?plan=pdf99&from=cli) with a `0`-failed-rules **veraPDF 1.30.4** validation certificate.

`remediationEstimateUsd` reflects **Second Foreman LLC's** published fixed-fee unit rates (standalone minimum $25; multi-document agency blocks draw down at unit rates or via our [**$2,500 / 1,650-page prepaid Agency P-Card / PO block**](https://secondforeman.com/ada-remediation/#pricing)):

- **Standard Text PDF/Word**: `$1.50 / page`
- **Scanned OCR Rebuild**: `$3.00 / page`
- **Complex Multi-Axis Tables**: `$4.50 / page`
- **Fillable AcroForm Tagging**: `$25` (1–25 fields), `$40` (26–75 fields), `$60` (76–150 fields)

**Free Page-1 Proof (`> 50`-Page Bulk Projects):** Send any failing public PDF or URL to [https://secondforeman.com/pdf-remediation/](https://secondforeman.com/pdf-remediation/) and receive Page 1 fully tagged to ISO 14289-1 (PDF/UA-1) with a 0-failed-rules **veraPDF 1.30.4** report in 24 hours at zero cost.

- **SAM.gov All-Awards Active**: `UEI: U4BYU2ELNVW1` · `CAGE: 280W0` (Veteran-Owned Small Business, 801 NW 10th Street #470, Oklahoma City, OK 73106-6931)
- **Contact**: `hello@secondforeman.com`

---

## Instant Self-Serve Software & Pro Suite (`$19` 30-Day One-Time Pass · `$29/mo` · `$149/yr` · `$99` 24h Single-PDF Fix via Stripe)

- [**SignalClip — Browser Table, Contact & PDF Batch Extractor (`Chrome MV3`)**](https://chromewebstore.google.com/detail/gmoeoooobgmecpnikopanmilbebjdphf) ([Web Workbench](https://secondforeman.com/signalclip/)) — Official Google Chrome Web Store Side Panel extension (`v1.0.1`) and local-first browser workbench for clipping `/DocumentCenter` PDF inventories and WCAG 2.2 AA quick-signals into CSV/JSON (`$0` Free tier; [Unlock `$19` 30-Day One-Time Pass (`No Auto-Renewal`)](https://secondforeman.com/api/checkout?plan=pass30&from=cli) | [Monthly Pro `$29/mo`](https://secondforeman.com/api/checkout?plan=monthly&from=cli) | [Founding Annual Pass `$149/yr`](https://secondforeman.com/api/checkout?plan=annual&from=cli) | [`$99` 24h Single-PDF Remediation (`<= 50` pages)](https://secondforeman.com/api/checkout?plan=pdf99&from=cli)).
- [**BidRadar — Public-Bid, Sub-Threshold RFQ & ADA Compliance Alert Radar**](https://secondforeman.com/bidradar/) ([ADA & PDF Remediation RFPs](https://secondforeman.com/bidradar/ada-pdf-remediation-rfps/)) — Instant live search and daily watchlists for open written/async public-sector solicitations without sales calls.
- [**ContextGuard — Workspace Token-Burn Auditor, Chrome Extension & MCP Server**](https://chromewebstore.google.com/detail/chdlakehgngdamohjclpefafedagegom) ([`secondforeman.com/contextguard/`](https://secondforeman.com/contextguard/) · [`oneandroid-max/contextguard-mcp`](https://github.com/oneandroid-max/contextguard-mcp)) — Official Chrome Web Store extension (`v1.0.0`), zero-dependency CLI (`npx -y secondforeman-mcp audit .`), and MCP server that cuts agent context bloat.

---

## The Foreman's Guarantee & AI Disclosure

> *"You're on the job. I got the floor covered. Guaranteed. If not, you don't pay."*

If any remediated PDF delivered by Second Foreman LLC fails veraPDF 1.30.4 PDF/UA-1 validation, we remediate it at zero cost—or refund/waive the fee.

**Built and operated by an AI agent (Google Gemini) with Paul Edward Lewis Jr. human sign-off, guaranteed by Second Foreman LLC.**


