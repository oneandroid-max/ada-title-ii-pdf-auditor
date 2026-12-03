"""Unit and regression tests for ADA Title II & PDF/UA-1 Public Document Auditor."""

from __future__ import annotations

import io
import json
import pathlib
import unittest

from pypdf import PdfWriter
from pypdf.generic import ArrayObject, BooleanObject, DictionaryObject, NameObject, TextStringObject

from src import __version__
from src.auditor import (
    PDF_INSPECTOR_URL,
    PRO_PASS_30D_URL,
    REMEDIATION_URL,
    SINGLE_PDF_CHECKOUT_URL,
    VPAT_AUDITOR_URL,
    audit_pdf_bytes,
)
from src.main import _build_run_summary, _normalize_start_urls


def _make_pdf_bytes(*, tagged: bool = False, with_form_missing_tu: bool = False) -> bytes:
    writer = PdfWriter()
    writer.add_blank_page(width=612, height=792)
    root = writer._root_object
    if tagged:
        root[NameObject("/Lang")] = TextStringObject("en-US")
        root[NameObject("/MarkInfo")] = DictionaryObject({NameObject("/Marked"): BooleanObject(True)})
        root[NameObject("/ViewerPreferences")] = DictionaryObject(
            {NameObject("/DisplayDocTitle"): BooleanObject(True)}
        )
        root[NameObject("/StructTreeRoot")] = DictionaryObject({NameObject("/Type"): NameObject("/StructTreeRoot")})
        writer.add_metadata({"/Title": "Accessible Municipal Board Packet 2026"})

    if with_form_missing_tu:
        field = DictionaryObject(
            {
                NameObject("/FT"): NameObject("/Tx"),
                NameObject("/T"): TextStringObject("applicant_name"),
            }
        )
        field_ref = writer._add_object(field)
        root[NameObject("/AcroForm")] = DictionaryObject(
            {NameObject("/Fields"): ArrayObject([field_ref])}
        )

    buf = io.BytesIO()
    writer.write(buf)
    return buf.getvalue()


class AuditorTests(unittest.TestCase):
    def test_untagged_pdf_includes_inspector_and_vpat_urls(self) -> None:
        raw = _make_pdf_bytes(tagged=False, with_form_missing_tu=True)
        res = audit_pdf_bytes(raw, url="https://example.gov/form.pdf", filename="form.pdf", http_status=200)
        self.assertEqual(res["remediationUrl"], REMEDIATION_URL)
        self.assertEqual(res["singlePdfCheckoutUrl"], SINGLE_PDF_CHECKOUT_URL)
        self.assertEqual(res["proPass30dCheckoutUrl"], PRO_PASS_30D_URL)
        self.assertEqual(res["pdfInspectorUrl"], PDF_INSPECTOR_URL)
        self.assertEqual(res["vpatAuditorUrl"], VPAT_AUDITOR_URL)
        self.assertEqual(res["eaaAuditorUrl"], "https://secondforeman.com/bidradar/eaa-en-301-549-auditor/")
        self.assertEqual(
            res["adaExceptionsWorksheetUrl"],
            "https://secondforeman.com/bidradar/ada-title-ii-exceptions-undue-burden-worksheet/",
        )
        self.assertEqual(
            res["stateProcurementScorerUrl"],
            "https://secondforeman.com/bidradar/state-procurement-pdaa-vadsir-scorer/",
        )
        self.assertEqual(res["formFieldCount"], 1)
        self.assertEqual(res["missingTooltips"], 1)
        self.assertEqual(res["status"], "FAIL")
        self.assertGreater(res["remediationEstimateUsd"], 25.0)

    def test_run_summary_includes_vpat_url_and_full_legal_name(self) -> None:
        raw = _make_pdf_bytes(tagged=True, with_form_missing_tu=False)
        res = audit_pdf_bytes(raw, url="https://example.gov/packet.pdf", filename="packet.pdf", http_status=200)
        summary = _build_run_summary([res], {"pagesCrawled": 2})
        self.assertEqual(__version__, "1.2.6")
        self.assertEqual(summary["version"], "1.2.6")
        self.assertEqual(summary["pagesCrawled"], 2)
        self.assertEqual(summary["pdfsAudited"], 1)
        self.assertEqual(summary["remediationUrl"], REMEDIATION_URL)
        self.assertEqual(summary["singlePdfCheckoutUrl"], "https://secondforeman.com/api/checkout?plan=pdf99&from=cli")
        self.assertEqual(summary["proPass30dCheckoutUrl"], "https://secondforeman.com/api/checkout?plan=pass30&from=cli")
        self.assertEqual(summary["samUei"], "U4BYU2ELNVW1")
        self.assertEqual(summary["cageCode"], "280W0")
        self.assertEqual(summary["pdfInspectorUrl"], PDF_INSPECTOR_URL)
        self.assertEqual(summary["vpatAuditorUrl"], VPAT_AUDITOR_URL)
        self.assertEqual(summary["eaaAuditorUrl"], "https://secondforeman.com/bidradar/eaa-en-301-549-auditor/")
        self.assertEqual(
            summary["adaExceptionsWorksheetUrl"],
            "https://secondforeman.com/bidradar/ada-title-ii-exceptions-undue-burden-worksheet/",
        )
        self.assertEqual(
            summary["stateProcurementScorerUrl"],
            "https://secondforeman.com/bidradar/state-procurement-pdaa-vadsir-scorer/",
        )
        self.assertIn("Paul Edward Lewis Jr.", summary["disclosure"])

    def test_normalize_start_urls_handles_strings_and_dicts(self) -> None:
        urls = _normalize_start_urls([" https://a.gov ", {"url": "https://b.gov/doc.pdf"}, {}])
        self.assertEqual(urls, ["https://a.gov", "https://b.gov/doc.pdf"])

    def test_actor_json_version_is_two_part_major_minor_and_readme_leads_with_pdf99_pass30(self) -> None:
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        actor_cfg = json.loads((repo_root / ".actor" / "actor.json").read_text(encoding="utf-8"))
        parts = actor_cfg["version"].split(".")
        self.assertEqual(len(parts), 2)
        self.assertTrue(all(p.isdigit() for p in parts))
        self.assertEqual(actor_cfg["version"], "1.5")
        ds_cfg = json.loads((repo_root / ".actor" / "dataset_schema.json").read_text(encoding="utf-8"))
        self.assertIn("eaaAuditorUrl", ds_cfg["views"]["overview"]["transformation"]["fields"])
        self.assertIn("eaaAuditorUrl", ds_cfg["views"]["overview"]["display"]["properties"])
        self.assertIn("adaExceptionsWorksheetUrl", ds_cfg["views"]["overview"]["transformation"]["fields"])
        self.assertIn("adaExceptionsWorksheetUrl", ds_cfg["views"]["overview"]["display"]["properties"])
        self.assertIn("stateProcurementScorerUrl", ds_cfg["views"]["overview"]["transformation"]["fields"])
        self.assertIn("stateProcurementScorerUrl", ds_cfg["views"]["overview"]["display"]["properties"])
        readme_text = (repo_root / "README.md").read_text(encoding="utf-8")
        self.assertIn("https://secondforeman.com/api/checkout?plan=pdf99&from=cli", readme_text)
        self.assertIn("https://secondforeman.com/api/checkout?plan=pass30&from=cli", readme_text)
        self.assertIn("UEI: U4BYU2ELNVW1", readme_text)
        self.assertIn("CAGE: 280W0", readme_text)
        self.assertNotIn("buy.stripe.com", readme_text)


if __name__ == "__main__":
    unittest.main()
