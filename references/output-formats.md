# Output Formats

Pilih output format dari permintaan. **Instruksi user eksplisit** paling tinggi, lalu schema platform, lalu default.

Prinsip:

- Akurasi + ketidakpastian tidak boleh hilang hanya karena format lebih pendek.
- Jika user meminta **siap copy-paste** atau **format WhatsApp**, output hanya konten yang disalin; jangan tambah preface.
- Jika user meminta **artikel saja**, jangan tambah checklist, angle, rekomendasi, SEO, `notes_for_editor`, atau verification report.
- Panjang default mengikuti permintaan; jangan memaksakan artikel penuh untuk permintaan singkat.
- Jangan mengklaim `facts_checked: true`, `verification_status: verified`, `published`, `approved`, source, koreksi, tanggal, atau human review jika tidak terjadi.
- Internal notes dipisahkan dari konten siap terbit.

## 1. Markdown lengkap

Gunakan `references/output-template.md`. Frontmatter + artikel + `claim_ledger` + `sources` + `needs_verification` + `conflicts` + `corrections` bila relevan. `status` tetap `draft` atau `needs_verification` sampai approval. Source + verification note dapat disertakan di luar konten; tidak ada komentar internal di artikel.

## 2. Plain text

Tanpa frontmatter, `**`, `#`, `[teks](url)`, HTML, atau sintaks khusus platform kecuali diminta. Struktur:

```text
JUDUL

Lead...

Rincian:
- ...
- ...

Konteks...

Sumber:
1. Judul — Publisher
   URL
```

Pertahankan ketidakpastian + atribusi + sumber.

## 3. Copy-paste ringkas

Output pesan siap kirim tanpa komentar “berikut ini”. Jika user meminta code block agar formatting raw terlihat, respons boleh membungkus output dalam code block; isi kontennya tetap plain.

## 4. WhatsApp

WhatsApp formatting yang aman:

```text
*bold*
_italic_
~strikethrough~
• bullet
1. numbered
Raw URL
```

Monospace menggunakan tiga backtick sebelum dan sesudah teks; jangan bersarang di dalam contoh code block di atas.

Jangan pakai Markdown web `**bold**`, `# Heading`, `[text](url)`, `![image](...)`, HTML, YAML/frontmatter, atau tabel Markdown. Jangan bersarang formatting. Judul: `*JUDUL*`. Subjudul: `*Rincian:*`. Italic ketidakpastian: `_Catatan:..._`. Bullet `•`. Numbered `1.`. Link raw URL.

**Jangan memakai URL contoh pada output nyata.** Hanya sertakan URL source yang benar-benar diberikan/ditemukan + diperiksa bila relevan.

### WhatsApp artikel siap copy-paste

```text
*JUDUL AKURAT*

*[Kota/Lokasi, tanggal | konteks singkat]*

Lead paragraf pertama yang memuat hal paling penting + ketidakpastian jika perlu.

*Rincian:*
• Fakta 1.
• Fakta 2.
• Fakta 3.

*Kronologi:* (hapus jika tidak relevan)
• ...

*Konteks:* ...

*Klasifikasi:* Kategori | Subkategori | Tag | Jenis
```

Selanjutnya tambahkan:

```text
*Sumber:*
1. Judul sumber — Publisher
URL sumber
2. Judul sumber — Publisher
URL sumber
```

Catatan verifikasi hanya jika perlu:

```text
_Catatan: ..._
```

### WhatsApp ringkas

```text
*JUDUL*

Fakta inti singkat.

• Poin kunci 1.
• Poin kunci 2.
• Poin kunci 3.

_Catatan ketidakpastian jika perlu._

*Sumber:* ...
```

Untuk WhatsApp panjang, pecah menjadi beberapa pesan bernomor hanya jika user meminta; setiap pesan tetap menjaga konteks + ketidakpastian + source. Jangan memotong kalimat di tengah nama, angka, kutipan, atau URL.

### Koreksi format WhatsApp

```text
*KOREKSI BERITA*

*Klaim lama:* ...
*Klaim benar:* ...
*Sumber:* ...
*Diperbarui:* [tanggal jika diketahui]

Versi revisi...
```

Gunakan format koreksi hanya jika user meminta koreksi transparan. Jika user hanya meminta versi akhir, keluarkan versi revisi tanpa klaim lama.

## 5. WhatsApp generated inside Markdown response

Jika platform respons merender Markdown, untuk memberi user raw copy-paste bisa membungkus output WhatsApp dalam fenced `text` code block. Isi code block tidak boleh memakai `**`, `#`, atau `[x](url)`. Jangan mencampur Markdown luar ke dalam konten.

## 6. Klasifikasi

```yaml
category:
subcategory:
secondary_categories: []
tags: []
article_type:
urgency:
region:
audience:
language:
sensitivity: []
keywords: []
classification_reason:
category_confidence: high   # high | medium | low
needs_verification: []
```

Kalau user hanya meminta klasifikasi, jangan menulis artikel penuh. Kalau user minta kategori + tag saja, output hanya field terkait.

## 7. Edit + koreksi

```markdown
## Versi revisi
[Artikel revisi.]

## Perubahan penting
- [Perubahan akurasi/kronologi/atribusi/struktur/klasifikasi.]

## Klaim dikoreksi
- **Sebelum:** [klaim lama.]
- **Sesudah:** [klaim baru.]
- **Sumber:** [sumber.]
- **Alasan:** [mengapa.]

## Klaim dihapus
- [Klaim lama yang tidak lagi dipakai.]

## Klaim baru
- Tidak menambahkan klaim baru.   <!-- gunakan hanya jika benar -->
<!-- atau daftar klaim baru + sumber + verification_status -->

## Perlu verifikasi
- [PERLU VERIFIKASI]

## Klasifikasi
[Kategori/tag.]
```

Kalau output WhatsApp + koreksi, convert sintaks ini ke `*` + `•`, hapus HTML comments + `[PERLU VERIFIKASI]` hanya boleh tetap sebagai teks `[PERLU VERIFIKASI]`, bukan formatting link. `[PERLU VERIFIKASI]` adalah placeholder internal, bukan URL WhatsApp. Jangan pernah convertnya jadi `[PERLU VERIFIKASI](url)`.

## 8. Breaking / match / result update

```text
Judul:
Lead:
match_state / event_state:
as_of:
what_is_confirmed:
what_is_pending:
what_is_contradicted_or_corrected:
scorers_details_if_verified:
standings_if_verified_and_current:
provisional_or_final:
sources:
corrections:
needs_verification:
```

Untuk hasil olahraga, orientasi skor harus jelas. Contoh format, bukan klaim fakta: `HOME_TEAM home_score-away_score AWAY_TEAM`. Jangan menulis tim lawan kalah sebaliknya. Babak pertama vs hasil akhir vs klasemen provisional dipisahkan.

## 9. JSON

Hanya output JSON valid jika user meminta atau platform schema meminta. Field kosong boleh `""`, `[]`, `null`, atau `unknown`, tetapi jangan mengarang. Minimal:

```json
{
  "title": "",
  "summary": "",
  "lead": "",
  "body": "",
  "language": "id",
  "article_type": "straight_news",
  "category": "",
  "subcategory": "",
  "tags": [],
  "keywords": [],
  "classification_reason": "",
  "category_confidence": "unknown",
  "sources": [],
  "claim_ledger": [],
  "needs_verification": [],
  "conflicts": [],
  "corrections": [],
  "risks": [],
  "assumptions": [],
  "verification_status": "needs_verification",
  "status": "draft"
}
```

JSON output tidak boleh punya komentar. Jika schema platform sudah ada, pakai schema itu + jangan menambah field jika target tidak menerima.

## 10. Source list format

```text
1. [Judul]. [Publisher]. [Tanggal terbit jika ada]. [URL jika ada]. Diakses [tanggal akses jika relevan].
```

Jangan membuat source title/URL. Jika source user diberikan tanpa URL, tulis `URL tidak tersedia`. Jika source diakses, `accessed_at` diisi. Jika source hanya klaim user, `type: user_provided` di ledger internal; jangan menyatakan independent verification.

## 11. Smart output selection

| Permintaan | Output |
|---|---|
| “buatkan berita” | artikel akurat; format default Markdown; verification + source; tidak auto-publishing |
| “buatkan berita tentang X hari ini” | breaking/update + `as_of` + verified vs pending + sumber terbaru |
| “Persib kalah 0-3” | koreksi klaim + versi akhir + hapus kontradiksi + source |
| “format untuk siap copy paste ke WhatsApp” | hanya WhatsApp content; no YAML; `*`, `•`, raw URLs |
| “WhatsApp ringkas” | short version + klaim kritis + ketidakpastian + sumber |
| “klasifikasikan sendiri” | kategori + sub + tag + jenis + urgensi + wilayah + confidence + reason |
| “lebih pintar akurat cepat” | research terarah + claim ledger + stop rules + koreksi + output pendek tetapi tidak kehilangan fakta kritis |

## 12. Mechanical checker

Bila output disimpan sebagai Markdown file:

```sh
python3 ~/.agents/skills/skill-agent-berita/scripts/check_article.py article.md --strict
python3 ~/.agents/skills/skill-agent-berita/scripts/check_article.py article.md --format whatsapp
```

Checker hanya mekanis. `OK` tidak berarti fakta benar, source kuat, quote exact, atau human approval.
