# Skill Agent Berita

**Wartawan AI senior + editor akurasi untuk membuat berita yang cepat, jujur, kontekstual, menarik, dan terverifikasi.**

`skill-agent-berita` adalah skill reusable untuk **OpenCode, Claude Code, Codex, dan agent AI lain yang membaca `SKILL.md` + references**. Tema bisa apa saja; agent mengklasifikasikan kategori, subkategori, tag, jenis berita, urgensi, wilayah, audience, bahasa, sensitivitas, dan confidence secara otomatis.

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Skill format](https://img.shields.io/badge/Skill-SKILL.md-blue.svg)](#struktur-repo)
[![Fast-Accuracy](https://img.shields.io/badge/Workflow-Fast--Accuracy-purple.svg)](#fast-accuracy)

---

## Kenapa skill ini?

Banyak AI menulis berita yang mulus tetapi lemah pada sumber, nama, kutipan, angka, kronologi, ketidakpastian, dan koreksi. Skill ini mengubah prosesnya menjadi alur redaksi terkontrol:

```text
pahami permintaan + koreksi terbaru
→ ekstrak klaim kritis
→ cari sumber primer/resmi + sumber independen kuat
→ verifikasi nama, angka, kutipan, kronologi, status
→ tulis versi akurat terpendek
→ scan kontradiksi + koreksi
→ klasifikasi + format output
→ verifikasi manusia sebelum publishing
```

**Akurasi dulu. Kecepatan dicapai dengan research terarah, bukan dengan melewati verifikasi.**

## Fitur

### Fast-Accuracy

- Research terarah + pemeriksaan independen paralel bila tools tersedia.
- Research depth `flash`, `quick`, `breaking`, `standard`, `deep`.
- Klaim kritis + source mapping + stop rules; tidak mengulang query gagal tanpa mengubah pendekatan.
- Pengecekan source original, update, koreksi, clarification, dan konflik.
- Ketidakpastian tetap disampaikan; tidak mengarang fakta, kutipan, sumber, angka, wawancara, foto, kredit, atau byline.
- Status `as_of`, `event_date`, `published_at`, `updated_at`, `accessed_at`, `match_state`, `event_state`, dan `corrections`.

### Claim ledger

Setiap klaim penting dicatat dengan:

```text
claim · claim_type · importance · verification_status · source_ids
evidence · confidence · checks · caveat · correction · needs_verification
```

Status klaim:

```text
verified · attributed_claim · unverified · not_checked
contradicted · conflict · inference · opinion · corrected
```

### Standar wartawan senior

- Judul akurat + tidak clickbait.
- Lead + inverted pyramid + nut graph + konteks + kronologi + dampak + reaksi + hal pending.
- Fakta, klaim, kutipan, parafrase, attributed claim, analisis, inference, opini, spekulasi dipisahkan.
- Kutipan verbatim + konteks + atribusi; tidak membuat kutipan.
- Nama, ejaan, gelar, jabatan, organisasi, lokasi, angka, unit, tanggal, waktu, sumber angka, status kasus dicek.
- Keadilan, proporsionalitas, privasi, pencemaran nama baik, kerugian, hak cipta, SARA, anak di bawah umur, klaim medis/hukum/keuangan, sensitivitas.
- Klaim serius hati-hati; pihak terkait + bantahan + konteks bila relevan.
- Koreksi transparan; klaim lama tidak tersisa di judul, lead, isi, ringkasan, SEO, kronologi, kutipan, source note, atau `claim_ledger`.
- Tidak mempublishing, commit, push, mengirim, atau memanggil API tanpa persetujuan eksplisit + verifikasi editor.

### Jenis berita

```text
straight_news · breaking · update · correction · feature · investigation
analysis · opinion · explainer · profile · interview · kronologi
press_release · fact_check · review · preview · recap · obituary
```

Sports, politik, hukum, kriminal, medis, sains, teknologi, keuangan, press release, fact check, investigasi, dan feature punya checklist khusus.

### Output siap pakai

- Markdown + frontmatter + claim ledger + sources.
- Plain text + copy-paste.
- **WhatsApp siap copy-paste:** `*bold*`, `_italic_`, `•`, `1.`, raw URL; tanpa `**`, `#`, Markdown links, tabel, HTML, YAML, atau catatan internal.
- WhatsApp ringkas.
- Ringkas + lengkap.
- Koreksi + versi akhir.
- Klasifikasi saja.
- Angle recommendation.
- Claim ledger.
- JSON.
- Schema platform.

### Klasifikasi otomatis

```yaml
category:
subcategory:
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
```

Taxonomy lengkap: [`references/taxonomy.md`](references/taxonomy.md).

---

## Instalasi cepat

### 1. Clone

```bash
git clone https://github.com/natedekaka/skill-agent-berita.git
cd skill-agent-berita
```

### 2. Pasang

```bash
./install.sh
```

Default: symlink ke:

```text
~/.agents/skills/skill-agent-berita
```

`~/.agents/skills` dibaca oleh OpenCode + agent harness kompatibel. Installer **tidak menimpa atau menghapus** file/folder/symlink yang sudah ada.

### 3. Reload + pakai

**OpenCode:**

```text
/reload
```

atau mulai sesi baru. Contoh:

```text
@skill-agent-berita
Buat berita terverifikasi tentang [topik], klasifikasikan kategori + tag,
pisahkan fakta vs klaim, sertakan sumber + ketidakpastian,
dan siapkan output WhatsApp siap copy-paste. Jangan publishing.
```

**Claude Code / Codex / agent lain:** mulai sesi baru atau reload skills. Arahkan agent ke `SKILL.md` jika harness belum membaca direktori skills secara otomatis.

---

## Instalasi ke semua agent

```bash
./install.sh --all
```

Menambahkan symlink bila target belum ada ke:

```text
~/.agents/skills/skill-agent-berita
~/.claude/skills/skill-agent-berita
~/.codex/skills/skill-agent-berita
~/.config/opencode/skills/skill-agent-berita
```

Tidak ada target yang ditimpa. Beberapa harness juga membaca `.claude/skills`, `.agents/skills`, `.opencode/skills`, atau `.codex/skills` di level project; pakai custom target di bawah.

### Custom target

```bash
SKILL_INSTALL_DIR="$PWD/.opencode/skills/skill-agent-berita" ./install.sh
```

```bash
SKILL_INSTALL_DIR="$HOME/.claude/skills/skill-agent-berita" ./install.sh
```

### Manual

```bash
mkdir -p ~/.agents/skills/skill-agent-berita

cp SKILL.md ~/.agents/skills/skill-agent-berita/
cp -R references ~/.agents/skills/skill-agent-berita/
cp -R scripts ~/.agents/skills/skill-agent-berita/
```

### Memperbarui

```bash
cd skill-agent-berita
git pull
./install.sh
```

Karena instalasi memakai symlink, perubahan repo biasanya langsung terlihat setelah reload. Jika memasang dengan cara copy, salin ulang file.

### Mencopot

Hapus hanya symlink, bukan repo/skill lain. Contoh:

```bash
rm ~/.agents/skills/skill-agent-berita
```

Jangan `rm -rf` target sebelum memastikan target benar symlink milik repo ini. Jika custom target dipakai, cocokkan path dulu.

---

## Contoh prompt

```text
@skill-agent-berita Buat berita breaking terverifikasi tentang [peristiwa hari ini].
Pisahkan fakta vs klaim vs ketidakpastian, verifikasi kronologi + angka + kutipan,
cari sumber resmi + independen, klasifikasikan otomatis, output Markdown + sumber,
dan daftar [PERLU VERIFIKASI].
```

```text
@skill-agent-berita Koreksi artikel ini. Klaim terbaru: [klaim lama] harus menjadi
[klaim baru]. Hapus kontradiksi di judul/lead/isi/ringkasan/SEO/kronologi/sumber,
update claim_ledger + corrections, verifikasi ulang klaim terkait, output versi akhir.
```

```text
@skill-agent-berita Buat artikel ini format untuk siap copy paste ke WhatsApp.
Hanya output pesan WhatsApp. Pakai *bold*, _italic_, •, raw URL.
Jangan tambahkan klaim, sumber, atau ketidakpastian baru.
```

```text
@skill-agent-berita Klasifikasikan artikel ini ke kategori utama, subkategori,
tag, jenis berita, urgensi, wilayah, audience, bahasa, sensitivitas, SEO keyword,
alasan klasifikasi, confidence. Jangan mengarang kategori.
```

```text
@skill-agent-berita Buat 3–5 angle berita yang menarik + rekomendasi terbaik,
nilai timeliness/impact/novelty/conflict/human interest, klaim yang perlu dibuktikan,
sumber/verifikasi, risiko kerugian. Jangan mengarang fakta.
```

---

## Contoh output WhatsApp

```text
*JUDUL AKURAT*

Lead paragraf pertama dengan fakta paling penting + ketidakpastian bila perlu.

*Rincian:*
• Fakta 1.
• Fakta 2.
• Fakta 3.

*Konteks:* ...

*Sumber:*
1. Judul sumber — Publisher
URL sumber
```

Ganti konten placeholder dengan fakta/source yang benar-benar diverifikasi. Contoh ini bukan berita.

---

## Referensi

| File | Fungsi |
|---|---|
| [`SKILL.md`](SKILL.md) | Workflow utama + aturan wartawan + publishing gate |
| [`references/fast-accuracy.md`](references/fast-accuracy.md) | Research + verification + speed + correction + domain checklists |
| [`references/claim-ledger.md`](references/claim-ledger.md) | Claim verification + source mapping + conflict + correction |
| [`references/source-policy.md`](references/source-policy.md) | Hierarchy + citations + quotes + numbers + provenance + koreksi |
| [`references/ethics.md`](references/ethics.md) | Fairness + harm + privacy + defamation + AI + sensitive topics |
| [`references/style-guide.md`](references/style-guide.md) | Bahasa + struktur + atribusi + nama + angka + SEO + formatting |
| [`references/taxonomy.md`](references/taxonomy.md) | Kategori + tag + jenis + urgensi + confidence + klasifikasi |
| [`references/output-template.md`](references/output-template.md) | Markdown + frontmatter + sources + claim ledger + checklist |
| [`references/output-formats.md`](references/output-formats.md) | Markdown + plain + WhatsApp + JSON + copy-paste + koreksi |
| [`scripts/check_article.py`](scripts/check_article.py) | Pemeriksaan mekanis + format + claim/source + placeholder |

---

## Checker opsional

Skill tidak mewajibkan script untuk menulis berita. Checker hanya memeriksa **format + kelengkapan mekanis**, bukan menguji kebenaran fakta, kualitas source, exactness kutipan, kebaruan, atau human approval.

### Prasyarat checker

- Python 3
- `PyYAML`

```bash
python3 -m pip install pyyaml
```

### Artikel Markdown

```bash
python3 scripts/check_article.py article.md --strict
```

### WhatsApp

```bash
python3 scripts/check_article.py article.txt --format whatsapp
```

### Plain

```bash
python3 scripts/check_article.py article.txt --format plain
```

### Tests

```bash
python3 -m unittest discover -s tests -v
```

---

## Batas + verifikasi

Skill membantu meneliti + menulis, tetapi **tidak menjamin nol kesalahan**. Untuk berita publishing, perlu:

- verifikasi sumber primer + konteks;
- pengecekan nama, jabatan, kutipan, angka, kronologi, koreksi terbaru;
- peninjauan editor manusia senior;
- pengecekan legal/etika + privasi + kerugian untuk klaim sensitif;
- kredit + izin gambar;
- schema platform + persetujuan eksplisit;
- proses koreksi.

Skill ini bukan nasihat hukum, medis, keuangan, atau hukum pers. Jangan gunakan untuk membuat berita palsu, pencemaran nama baik, konten menipu, eksploitasi, disinformasi, atau mempublishing informasi tanpa dasar.

---

## Struktur repo

```text
skill-agent-berita/
├── SKILL.md                 # instruksi utama skill
├── references/              # panduan verifikasi, etika, source, style, output, taxonomy
├── scripts/check_article.py # checker mekanis opsional
├── tests/                   # test checker
├── install.sh               # installer symlink aman
├── README.md                # panduan ini
├── LICENSE                  # MIT
└── .github/workflows/       # test CI
```

## Kontribusi

Pull request kecil + test + contoh kasus akurasi + penjelasan sumber perubahan. Jangan commit secrets, data pribadi, source tidak bisa dipublish, atau klaim fiktif seolah-olah fakta. Jika perubahan menyentuh aturan verifikasi/etika, jelaskan risiko false positive + false negative.

## Lisensi

[MIT](LICENSE). Copyright © 2026 natedekaka.
