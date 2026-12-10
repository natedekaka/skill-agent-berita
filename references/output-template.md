# Template Output Berita

Gunakan template ini untuk output Markdown default. Jangan mengisi placeholder dengan klaim palsu. Kosongkan field yang tidak diketahui atau tandai `[PERLU VERIFIKASI]`. Sebelum publishing, hapus semua placeholder, `notes_for_editor`, dan bagian verifikasi yang tidak sesuai schema.

## Frontmatter + artikel

```markdown
---
title: ""                    # Judul utama akurat, tidak clickbait
slug: ""                     # lowercase kebab-case; kosongkan jika belum diketahui
date: ""                     # ISO-8601 tanggal kejadian/publikasi sesuai konteks; kosongkan jika tidak diketahui
published_at: ""             # ISO-8601; kosongkan untuk draft
updated_at: ""               # ISO-8601; kosongkan jika belum ada koreksi/update
as_of: ""                    # ISO-8601; snapshot/pengecekan terbaru; kosongkan jika tidak diketahui
event_date: ""               # Tanggal kejadian; kosongkan jika tidak diketahui
event_state: ""              # scheduled | in_progress | first_half | halftime | second_half | full_time | final | postponed | cancelled | updated | corrected | unknown
match_state: ""              # Alias event_state untuk olahraga; kosongkan jika tidak relevan
author: ""                   # Nama hanya dari pengguna/redaksi; jangan dikarang
editor: ""                   # Nama editor hanya jika diketahui/diberikan
language: id                 # id | en | ...
location: ""                 # Lokasi kejadian; kosongkan jika tidak diketahui
region: ""                   # Wilayah klasifikasi; kosongkan jika tidak relevan

summary: ""                  # Ringkasan akurat, bukan klaim baru
lead: ""                     # Lead artikel
article_type: straight_news  # straight_news | breaking | update | feature | investigation | analysis | opinion | explainer | profile | interview | kronologi | press_release | fact_check | review | preview | recap | correction

category: ""                 # Kategori utama; klasifikasi otomatis bila kosong
subcategory: ""              # Subkategori bila ada
secondary_categories: []     # Kategori silang bila schema memungkinkan
tags: []                     # 3–8 tag spesifik
keywords: []                 # SEO keyword natural, tidak dipaksakan
audience: umum               # Target pembaca
urgency: biasa               # breaking | penting | biasa | evergreen | follow_up
sensitivity: []              # legal | defamation | privacy | medical | minors | crime | sara | political | religious | financial | copyright | ai_disclosure | sensitive
classification_reason: ""    # Alasan singkat kategori/tag
category_confidence: medium  # high | medium | low
output_format: markdown      # markdown | plain | whatsapp | whatsapp_short | short | full | json | claim_ledger | platform
research_depth: standard     # flash | quick | breaking | standard | deep

seo_title: ""                # Tidak lebih kuat/menyesatkan dari title + isi
seo_description: ""          # Akurat, ringkas, tidak clickbait
canonical_url: ""            # Kosongkan kecuali sudah ada/ditentukan
image: ""                    # Path/URL hanya jika benar dan berhak digunakan
image_alt: ""                # Alt text informatif
image_caption: ""            # Caption tidak menambah klaim tidak terverifikasi
image_credit: ""             # Kredit hanya jika diketahui dan benar
image_type: ""               # original | file | archive | illustration | ai_generated | screenshot | map | chart

sources: []                  # Lihat format sumber di bawah; `id` menghubungkan claim_ledger.source_ids
claim_ledger: []             # Verifikasi per klaim; lihat references/claim-ledger.md
quotes_checked: false        # true hanya jika kutipan benar-benar dicocokkan
facts_checked: false         # true hanya jika verifikasi fakta dilakukan
verification_status: needs_verification  # draft | needs_verification | ready_for_editor | approved | published
needs_verification: []       # Klaim/field yang masih perlu dicek
conflicts: []                # Konflik sumber / klaim yang belum selesai
risks: []                    # Risiko legal/etika/privasi/kerugian/sumber
assumptions: []              # Asumsi eksplisit; kosongkan jika tidak ada
corrections: []              # Koreksi nyata; kosongkan untuk draft
correction_reason: ""        # Alasan koreksi jika ada
ai_disclosure: ""            # Contoh: "Draft dibantu AI; perlu verifikasi dan approval editor."
notes_for_editor: []         # Catatan internal; pisahkan dari konten siap terbit
status: draft                # draft | needs_verification | ready_for_editor | approved | published
---

# [Judul berita]

[Lead: paragraf pertama akurat dan ringkas. Jangan memasukkan klaim yang tidak didukung.]

[Nut graph: mengapa hal ini penting, dengan ketidakpastian yang perlu dipertahankan.]

## [Subjudul relevan]

[Isi berita. Gunakan atribusi presisi. Bedakan fakta, klaim, analisis, dan opini.]

### Kronologi

- [Tanggal/waktu yang diketahui]: [peristiwa yang didukung sumber.]
- [PERLU VERIFIKASI]: [hal yang belum pasti.]

<!-- Hapus bagian kronologi jika tidak relevan atau jika tidak ada data. Jangan meninggalkan komentar placeholder untuk publishing. -->

### Konteks

[Latar belakang relevan.]

### Dampak

[Dampak yang didukung sumber.]

### Tanggapan pihak terkait

[Konfirmasi, klarifikasi, sanggahan, penolakan, pernyataan, atau status respons yang akurat. Jangan membuat respons.]

### Hal yang belum diketahui

- [Pertanyaan atau klaim yang perlu verifikasi.]

## Sumber

- [Judul sumber]. [Publisher]. [Tanggal terbit bila ada]. [URL bila ada]. Diakses [tanggal akses bila relevan].
```

## Format sumber

```yaml
sources:
  - id: s1               # ID lokal untuk claim_ledger.source_ids; jangan dikarang kalau tidak dipakai
    title: ""              # Judul sumber; jangan dikarang
    publisher: ""          # Media, lembaga, organisasi, atau penulis
    author: ""             # Penulis jika diketahui
    url: ""                # URL hanya jika benar; kosongkan jika tidak ada
    published_at: ""       # Tanggal terbit jika diketahui; kosongkan jika tidak
    updated_at: ""         # Tanggal update sumber jika diketahui
    accessed_at: ""        # Tanggal akses jika diperiksa; kosongkan jika tidak
    event_date: ""         # Tanggal kejadian jika relevan
    type: unknown          # primary | official | reputable | secondary | press_release | social | unknown
    quote_used: false      # Apakah kutipan langsung dipakai
    quote_text: ""         # Kutipan verbatim jika ada
    quote_context: ""      # Konteks kutipan
    claims_supported: []   # Klaim spesifik yang didukung sumber ini
    claims_not_supported: [] # Batasan sumber
    notes: ""              # Konflik, keterbatasan, akses, atau verifikasi tambahan
```

## Output singkat: klasifikasi

```yaml
category: ""
subcategory: ""
tags: []
article_type: ""
urgency: ""
region: ""
audience: ""
language: id
sensitivity: []
keywords: []
classification_reason: ""
category_confidence: high   # high | medium | low
needs_verification: []
```

## Output singkat: angle

```markdown
## Angle rekomendasi

### 1. [Nama angle]
- **Hook:** [Mengapa menarik tanpa sensasi.]
- **Pembaca:** [Siapa yang paling terbantu.]
- **Fakta inti:** [Klaim yang harus didukung.]
- **Sumber/verifikasi:** [Apa yang perlu dicari.]
- **Risiko:** [Kerugian/legal/etika/sumber.]

### 2. [Nama angle]
...

## Rekomendasi terbaik
**Pilih:** [Angle.]
**Alasan:** [Satu alasan singkat.]
```

## Output singkat: edit

```markdown
## Versi revisi
[Artikel revisi.]

## Perubahan penting
- [Perubahan struktur/akurasi/atribusi.]

## Klaim baru
- Tidak menambahkan klaim baru.  <!-- Jika benar. -->
<!-- Atau daftar klaim baru yang perlu sumber. -->

## Perlu verifikasi
- [PERLU VERIFIKASI]

## Klasifikasi
[Kategori/tag bila relevan.]
```

## Checklist verifikasi

```markdown
### Fakta
- [ ] Semua klaim penting didukung sumber atau ditandai `[PERLU VERIFIKASI]`.
- [ ] Kutipan cocok verbatim dengan sumber dan konteksnya tidak dipotong menyesatkan.
- [ ] Nama, gelar, jabatan, organisasi, lokasi, tanggal, waktu, angka, satuan, kronologi konsisten.
- [ ] Klaim serius memiliki sumber memadai.
- [ ] Status kasus akurat: diduga, dituduh, diselidiki, dilaporkan, diadili, divonis, atau terkonfirmasi.
- [ ] Fakta, klaim, analisis, opini, dan ketidakpastian terpisah.
- [ ] Tidak ada klaim baru di judul, lead, ringkasan, SEO, kutipan, caption, atau kesimpulan.
- [ ] Konteks, dampak, reaksi, sisi relevan, dan keterbatasan disertakan.
- [ ] Tidak ada plagiarisme.
- [ ] Koreksi dan pembaruan dicatat.

### Etika dan kerugian
- [ ] Pencemaran nama baik, privasi, martabat, hukum, SARA, hak cipta diperiksa.
- [ ] Pihak terkait diberi respons atau konteks bila relevan.
- [ ] Anak di bawah umur, korban, keluarga, pihak rentan, sumber dilindungi.
- [ ] Tidak ada sensasi, provokasi, stereotip, konspirasi, atau clickbait.
- [ ] Kerugian lebih kecil daripada manfaat informasi publik.
- [ ] Pengungkapan AI disiapkan bila diminta atau diwajibkan.

### Packaging
- [ ] Judul, lead, summary, SEO cocok dengan isi.
- [ ] Klasifikasi kategori/subkategori/tag/jenis/urgensi/wilayah/audience/language/sensitivity.
- [ ] `category_confidence` dan `classification_reason`.
- [ ] Sumber lengkap sebagaimana tersedia.
- [ ] Gambar berhak digunakan, kredit, caption, alt text, tipe gambar.
- [ ] `author`, `byline`, `image`, `image_credit`, `url`, `date`, `updated_at` tidak dikarang.
- [ ] `[PERLU VERIFIKASI]`, placeholder, `notes_for_editor` dihapus atau diselesaikan.
- [ ] Frontmatter cocok schema platform.
- [ ] `status` tetap `draft`/`needs_verification` sampai approval.
- [ ] Editor senior menyetujui; pengguna mengizinkan publishing eksplisit.
```

## Checklist khusus jenis

### Feature

- [ ] Narasi tidak membuat adegan tanpa sumber.
- [ ] Kronologi dan kutipan tetap akurat.
- [ ] Rekonstruksi ditandai sebagai rekonstruksi.
- [ ] Konteks dan fakta inti tetap jelas.

### Investigasi

- [ ] Bukti, klaim, inferensi, korelasi, kausalitas dipisahkan.
- [ ] Hambatan verifikasi dinyatakan.
- [ ] Pihak terkait diberi kesempatan menanggapi bila relevan.
- [ ] Kerugian serius mendapat review tambahan.
- [ ] Sumber internal/rahasia tidak terbocor.

### Opini

- [ ] Ditandai sebagai opini.
- [ ] Fakta pendukung terverifikasi.
- [ ] Argumen dipisahkan dari kenyataan.
- [ ] Kerugian dan target tidak menyerang karakter pribadi.

### Press release

- [ ] Ditandai sebagai pernyataan pihak terkait.
- [ ] Tidak ditampilkan sebagai verifikasi independen.
- [ ] Klaim dan kutipan diperiksa sesuai sumber yang diberikan.

### Fact check

- [ ] Klaim persis, pembuat klaim, tanggal, konteks.
- [ ] Bukti untuk/melawan.
- [ ] Sumber primer diperiksa bila tersedia.
- [ ] Rating konsisten dengan bukti.
- [ ] Batasan dan tanggal pengecekan.
- [ ] Pembaruan koreksi.

### Koreksi

- [ ] Apa yang keliru.
- [ ] Apa yang benar + sumber.
- [ ] Kapan koreksi dibuat.
- [ ] Semua tempat klaim lama dicabut/diperbaiki.
- [ ] Koreksi transparan, tidak menghapus diam-diam perubahan material.

## Format khusus platform

Jika platform sudah ada, periksa schema sebenarnya dan match field-nya. Contoh situs Markdown GitHub Pages atau Astro perlu frontmatter yang cocok dengan koleksi konten; Blogger memerlukan output sesuai proses posting; Laravel CMS memerlukan field migration/model/fillable/validation; platform lain memerlukan schema khusus.

Jangan menebak field wajib. Jika schema tidak ditemukan, output template ini + daftar field yang perlu dikonfirmasi. Jangan menerbitkan sampai schema dan approval jelas.
