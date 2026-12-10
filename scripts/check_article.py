#!/usr/bin/env python3
"""Mechanical checks for skill-agent-berita output.

This checker does not verify factual truth, source relevance, quote accuracy,
recency against an external source, or human approval. It checks structure,
required fields, source mapping, claim-ledger consistency, leftover placeholders,
simple correction leftovers, and WhatsApp formatting.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover - depends on environment
    yaml = None  # type: ignore[assignment]

CLAIM_TYPES = {
    "fact",
    "quote",
    "paraphrase",
    "attributed_claim",
    "inference",
    "analysis",
    "opinion",
    "prediction",
    "unknown",
    "correction",
}

VERIFICATION_STATUSES = {
    "verified",
    "attributed_claim",
    "unverified",
    "not_checked",
    "contradicted",
    "conflict",
    "inference",
    "opinion",
    "corrected",
}

CONFIDENCE_LEVELS = {"high", "medium", "low", "unknown"}
IMPORTANCE_LEVELS = {"critical", "high", "medium", "low"}
STATUSES = {"draft", "needs_verification", "ready_for_editor", "approved", "published"}
VERIFICATION_STATE = {"draft", "needs_verification", "ready_for_editor", "approved", "published"}

PLACEHOLDERS = [
    "[PERLU VERIFIKASI]",
    "[KOREKSI]",
    "[SUMBER?]",
    "[KUTIPAN PERLU DICOCOKKAN]",
    "[NAMA?]",
    "[TANGGAL?]",
    "[ANGKA?]",
    "[GAMBAR PERLU KREDIT]",
    "[PERLU KONFIRMASI PIHAK TERKAIT]",
    "[EDITOR REVIEW]",
    "[Judul berita]",
    "[Lead:",
    "[Nut graph:",
    "[Tanggal/waktu yang diketahui]:",
    "[PERLU VERIFIKASI]:",
]

MD_LINK_RE = re.compile(r"\[[^\]]+\]\([^)]+\)")
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+", re.MULTILINE)
WA_BOLD_RE = re.compile(r"\*\*[^*]+\*\*")
WA_LINK_RE = re.compile(r"\[[^\]]+\]\([^)]+\)")
TABLE_RE = re.compile(r"^\s*\|.*\|\s*$", re.MULTILINE)


def nonempty(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, dict)):
        return bool(value)
    return True


def as_list(value: Any) -> list[Any]:
    return value if isinstance(value, list) else []


def parse_markdown(text: str) -> tuple[dict[str, Any], str, list[str]]:
    problems: list[str] = []
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return {}, text, ["Frontmatter `---` tidak ditemukan di awal file."]
    match = re.match(r"\A---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|\Z)(.*)\Z", text, re.S)
    if not match:
        return {}, text, ["Frontmatter tidak lengkap: penutup `---` tidak ditemukan."]
    raw_fm, body = match.groups()
    if yaml is None:
        return {}, body, ["PyYAML tidak terpasang; frontmatter tidak bisa diperiksa."]
    try:
        data = yaml.safe_load(raw_fm) or {}
    except Exception as exc:  # noqa: BLE001 - report parser error plainly
        return {}, body, [f"YAML frontmatter invalid: {exc}"]
    if not isinstance(data, dict):
        return {}, body, ["Frontmatter harus berupa mapping/object."]
    return data, body, problems


def check_markdown(text: str, strict: bool) -> tuple[list[str], list[str]]:
    problems: list[str] = []
    warnings: list[str] = []
    fm, body, parse_problems = parse_markdown(text)
    problems.extend(parse_problems)
    if parse_problems:
        return problems, warnings

    required = ["title", "summary", "lead", "article_type", "category", "language", "sources"]
    if strict:
        required.extend(["claim_ledger", "needs_verification", "conflicts", "corrections", "verification_status", "status"])

    for field in required:
        if field not in fm:
            problems.append(f"Field wajib `{field}` hilang.")
        elif not nonempty(fm[field]) and field in {"title", "summary", "lead", "article_type", "category", "language", "sources"}:
            problems.append(f"Field `{field}` kosong.")

    title = fm.get("title", "")
    if isinstance(title, str) and title.startswith("[") and title.endswith("]"):
        problems.append("Judul masih placeholder.")

    sources = as_list(fm.get("sources"))
    if not sources:
        problems.append("`sources` harus berisi source nyata yang diberikan/ditemukan, atau source status eksplisit untuk draft; list kosong tidak bisa dipublishing.")
        if strict:
            problems.append("Strict mode: `sources` tidak boleh kosong.")

    source_ids: set[str] = set()
    for index, source in enumerate(sources, start=1):
        if not isinstance(source, dict):
            problems.append(f"`sources[{index}]` harus object.")
            continue
        label = source.get("id") or source.get("title") or f"#{index}"
        if source.get("id"):
            source_id = str(source["id"])
            if source_id in source_ids:
                problems.append(f"Source id duplikat: `{source_id}`.")
            source_ids.add(source_id)
        if not source.get("title"):
            problems.append(f"Source `{label}` tidak punya `title`.")
        if not source.get("publisher"):
            warnings.append(f"Source `{label}` tidak punya `publisher`.")
        if source.get("url"):
            url = str(source["url"])
            if not re.match(r"^https?://", url):
                problems.append(f"Source `{label}` punya URL yang tidak valid: `{url}`.")
            if url in {"https://example.com", "http://example.com"}:
                problems.append(f"Source `{label}` memakai URL contoh, bukan source nyata.")
        if source.get("type") == "user_provided" and source.get("url"):
            warnings.append(f"Source `{label}` ditandai user_provided tetapi punya URL; periksa provenance.")

    claims = as_list(fm.get("claim_ledger"))
    if strict and not claims:
        problems.append("Strict mode: `claim_ledger` klaim kritis tidak boleh kosong.")
    elif not claims:
        warnings.append("`claim_ledger` kosong; klaim penting perlu source mapping + verification status.")

    claim_ids: set[str] = set()
    for index, claim in enumerate(claims, start=1):
        if not isinstance(claim, dict):
            problems.append(f"`claim_ledger[{index}]` harus object.")
            continue
        cid = str(claim.get("id") or f"#{index}")
        if claim.get("id"):
            if cid in claim_ids:
                problems.append(f"Claim id duplikat: `{cid}`.")
            claim_ids.add(cid)
        if not claim.get("claim"):
            problems.append(f"Claim `{cid}` tidak punya `claim`.")

        claim_type = claim.get("claim_type", "fact")
        if claim_type not in CLAIM_TYPES:
            problems.append(f"Claim `{cid}` punya `claim_type` tidak dikenal: `{claim_type}`.")

        verification_status = claim.get("verification_status", "not_checked")
        if verification_status not in VERIFICATION_STATUSES:
            problems.append(f"Claim `{cid}` punya `verification_status` tidak dikenal: `{verification_status}`.")

        importance = claim.get("importance", "medium")
        if importance not in IMPORTANCE_LEVELS:
            problems.append(f"Claim `{cid}` punya `importance` tidak dikenal: `{importance}`.")

        confidence = claim.get("confidence", "unknown")
        if confidence not in CONFIDENCE_LEVELS:
            problems.append(f"Claim `{cid}` punya `confidence` tidak dikenal: `{confidence}`.")

        claim_sources = [str(v) for v in as_list(claim.get("source_ids"))]
        for source_id in claim_sources:
            if source_ids and source_id not in source_ids:
                problems.append(f"Claim `{cid}` menunjuk source id `{source_id}` yang tidak ada di `sources`.")
            elif not source_ids:
                warnings.append(f"Claim `{cid}` punya source id `{source_id}`, tetapi sources tidak memakai id.")

        if verification_status == "verified":
            if not claim_sources:
                problems.append(f"Claim `{cid}` berstatus `verified` tetapi `source_ids` kosong.")
            if not claim.get("evidence"):
                problems.append(f"Claim `{cid}` berstatus `verified` tetapi `evidence` kosong.")
            checks = claim.get("checks") or {}
            if isinstance(checks, dict) and checks.get("conflicts_checked") is False:
                warnings.append(f"Claim `{cid}` `verified` tetapi `checks.conflicts_checked` false.")
        elif verification_status in {"unverified", "not_checked"}:
            if not claim.get("needs_verification") and not claim.get("caveat"):
                warnings.append(f"Claim `{cid}` `{verification_status}` perlu `needs_verification` atau `caveat`.")
        elif verification_status == "conflict":
            if len(claim_sources) < 2:
                warnings.append(f"Claim `{cid}` `conflict` sebaiknya menunjuk minimal dua source atau menjelaskan sumber konflik.")
            if not claim.get("notes") and not claim.get("caveat"):
                problems.append(f"Claim `{cid}` `conflict` perlu menjelaskan perbedaan + batas verifikasi.")
        elif verification_status == "corrected":
            if not claim.get("correction"):
                problems.append(f"Claim `{cid}` `corrected` perlu `correction`.")
            if not claim.get("original_claim"):
                warnings.append(f"Claim `{cid}` `corrected` sebaiknya punya `original_claim`.")

    for list_field in ("needs_verification", "conflicts", "corrections"):
        if list_field in fm and not isinstance(fm[list_field], list):
            problems.append(f"`{list_field}` harus list.")

    verification_status = fm.get("verification_status", "needs_verification")
    if verification_status not in VERIFICATION_STATE:
        problems.append(f"`verification_status` tidak dikenal: `{verification_status}`.")
    status = fm.get("status", "draft")
    if status not in STATUSES:
        problems.append(f"`status` tidak dikenal: `{status}`.")

    if verification_status == "published" or status == "published":
        if not fm.get("facts_checked"):
            problems.append("`published` tetapi `facts_checked` bukan true.")
        if fm.get("needs_verification"):
            problems.append("`published` tetapi `needs_verification` masih berisi item.")
        if not (fm.get("approved") or verification_status == "approved" or status == "approved"):
            warnings.append("`published` perlu approval eksplisit; `approved` belum terlihat.")

    raw_notes = fm.get("notes_for_editor", [])
    note_values = [raw_notes] if isinstance(raw_notes, str) else as_list(raw_notes)
    notes_text = "\n".join(str(value) for value in note_values if isinstance(value, str))
    full_text = body + "\n" + notes_text

    if strict:
        for placeholder in PLACEHOLDERS:
            if placeholder in body:
                problems.append(f"Placeholder tersisa di artikel: `{placeholder}`.")
        if "notes_for_editor" in body:
            problems.append("`notes_for_editor` tidak boleh masuk konten artikel.")

    if verification_status in {"published", "approved"} or status in {"published", "approved"}:
        for placeholder in PLACEHOLDERS:
            if placeholder in full_text:
                problems.append(f"Placeholder `{placeholder}` tidak boleh tertinggal sebelum approved/published.")

    # Simple leftover check for explicit corrections shaped as objects.
    originals: list[str] = []
    for correction in as_list(fm.get("corrections")):
        if isinstance(correction, dict):
            for key in ("original_claim", "klaim_lama", "claim_lama", "before", "old_claim"):
                value = correction.get(key)
                if isinstance(value, str) and value.strip():
                    originals.append(value.strip())
    for old in originals:
        if old and old in body:
            problems.append(f"Klaim lama dari `corrections` masih tersisa di artikel: `{old}`.")

    return problems, warnings


def check_whatsapp(text: str) -> list[str]:
    problems: list[str] = []
    if WA_BOLD_RE.search(text):
        problems.append("WhatsApp memakai `**bold**`; gunakan `*bold*`.")
    if HEADING_RE.search(text):
        problems.append("WhatsApp tidak memakai heading `#`; gunakan baris `*Judul*`.")
    if WA_LINK_RE.search(text):
        problems.append("WhatsApp tidak memakai `[teks](url)`; gunakan raw URL.")
    if text.startswith("---\n") or "\n---\n" in text[:500]:
        problems.append("WhatsApp tidak memakai YAML/frontmatter.")
    if TABLE_RE.search(text):
        problems.append("WhatsApp tidak memakai tabel Markdown; pakai bullet atau pesan terpisah.")
    if "<" in text and re.search(r"<[a-zA-Z][^>]*>", text):
        problems.append("WhatsApp tidak memakai HTML.")
    if text.count("```") % 2 != 0:
        problems.append("Tanda monospace ``` tidak berpasangan.")
    if re.search(r"^\s*[-*]\s+", text, re.MULTILINE):
        problems.append("WhatsApp bullet disarankan `•`, bukan `-`/`*`.")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check structure of skill-agent-berita output.")
    parser.add_argument("path", type=Path, help="Markdown or WhatsApp text file")
    parser.add_argument("--format", choices=["markdown", "whatsapp", "plain"], default="markdown")
    parser.add_argument("--strict", action="store_true", help="Require claim ledger + no placeholders in final draft")
    args = parser.parse_args(argv)

    try:
        text = args.path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"ERROR: tidak bisa membaca file: {exc}", file=sys.stderr)
        return 2

    if args.format == "whatsapp":
        problems = check_whatsapp(text)
        warnings: list[str] = []
        if "[PERLU VERIFIKASI]" in text:
            warnings.append("Masih ada `[PERLU VERIFIKASI]`; hanya kirim jika memang masih draft.")
    elif args.format == "plain":
        problems = []
        warnings = [p for p in PLACEHOLDERS if p in text]
    else:
        problems, warnings = check_markdown(text, strict=args.strict)

    for warning in warnings:
        print(f"WARNING: {warning}")
    for problem in problems:
        print(f"ERROR: {problem}")

    if problems:
        print(f"FAILED: {len(problems)} error, {len(warnings)} warning.")
        return 1
    print(f"OK: pemeriksaan mekanis lulus; {len(warnings)} warning. Verifikasi fakta + human review tetap diperlukan.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
