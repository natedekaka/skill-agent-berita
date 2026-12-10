from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_article import check_markdown, check_whatsapp  # noqa: E402

VALID_MARKDOWN = """---
title: "Contoh berita terverifikasi"
summary: "Contoh summary."
lead: "Contoh lead."
article_type: straight_news
category: Olahraga
subcategory: Sepak Bola
tags: [contoh, verifikasi]
language: id
sources:
  - id: s1
    title: "Sumber contoh"
    publisher: "Penerbit contoh"
    url: "https://persib.co.id"
    accessed_at: 2026-12-11
    type: primary
claim_ledger:
  - id: c1
    claim: "Contoh klaim."
    claim_type: fact
    importance: critical
    verification_status: verified
    source_ids: [s1]
    evidence: "Sumber contoh mendukung klaim contoh."
    confidence: high
    checks:
      source_opened: true
      context_checked: true
      conflicts_checked: true
    caveat: ""
needs_verification: []
conflicts: []
corrections: []
verification_status: ready_for_editor
facts_checked: true
status: draft
---

# Contoh berita terverifikasi

Contoh lead.

Contoh isi.
"""


class CheckMarkdownTests(unittest.TestCase):
    def test_valid_strict_article(self) -> None:
        problems, _warnings = check_markdown(VALID_MARKDOWN, strict=True)
        self.assertEqual(problems, [])

    def test_verified_claim_requires_source_and_evidence(self) -> None:
        broken = VALID_MARKDOWN.replace("source_ids: [s1]", "source_ids: []")
        broken = broken.replace(
            'evidence: "Sumber contoh mendukung klaim contoh."',
            'evidence: ""',
        )
        problems, _warnings = check_markdown(broken, strict=True)
        self.assertTrue(any("`source_ids` kosong" in problem for problem in problems))
        self.assertTrue(any("`evidence` kosong" in problem for problem in problems))

    def test_rejects_placeholders_in_strict_mode(self) -> None:
        broken = VALID_MARKDOWN.replace("Contoh isi.", "Contoh isi. [PERLU VERIFIKASI]")
        problems, _warnings = check_markdown(broken, strict=True)
        self.assertTrue(any("[PERLU VERIFIKASI]" in problem for problem in problems))

    def test_rejects_unknown_verification_status(self) -> None:
        broken = VALID_MARKDOWN.replace(
            "verification_status: verified\n    source_ids",
            "verification_status: definitely_true\n    source_ids",
        )
        problems, _warnings = check_markdown(broken, strict=True)
        self.assertTrue(any("`verification_status` tidak dikenal" in problem for problem in problems))


class CheckWhatsAppTests(unittest.TestCase):
    def test_valid_whatsapp(self) -> None:
        text = """*JUDUL AKURAT*

Lead paragraf pertama.

*Rincian:*
• Fakta 1.
• Fakta 2.

*Sumber:*
1. Judul sumber — Publisher
https://persib.co.id
"""
        self.assertEqual(check_whatsapp(text), [])

    def test_rejects_markdown_web_formatting(self) -> None:
        text = """# Judul

**Bold**

- item

[link](https://persib.co.id)

| A | B |
|---|---|
| x | y |
"""
        problems = check_whatsapp(text)
        self.assertTrue(any("`**bold**`" in problem for problem in problems))
        self.assertTrue(any("heading" in problem for problem in problems))
        self.assertTrue(any("`[teks](url)`" in problem for problem in problems))
        self.assertTrue(any("tabel Markdown" in problem for problem in problems))
        self.assertTrue(any("`•`" in problem for problem in problems))


if __name__ == "__main__":
    unittest.main()
