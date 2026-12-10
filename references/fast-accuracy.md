# Fast-Accuracy Protocol

Tujuan: **berita lebih pintar, akurat, dan cepat**. Kecepatan berasal dari research yang terarah, reuse fakta terverifikasi, pemeriksaan paralel, dan output yang tidak berlebihan—bukan dari melewati verifikasi.

Aturan pengukuran: jangan mengklaim waktu aktual, jumlah sumber, atau tingkat akurasi yang tidak diukur. Katakan apa yang benar-benar diperiksa, apa yang tidak, dan apa yang masih `unverified`.

## 1. Triage permintaan

Sebelum research, tentukan:

```text
request_type: create | edit | verify | correct | classify | angle | format | publish_prepare
news_type: straight_news | breaking | update | feature | investigation | analysis | opinion | explainer | profile | interview | kronologi | press_release | fact_check | review | preview | recap | correction
output_format: markdown | plain | whatsapp | whatsapp_short | short | full | json | claim_ledger | platform
output_language:
length:
audience:
deadline_or_urgency:
facts_already_given:
sources_already_given:
latest_corrections:
must_not_change:
publishing_target:
```

Pilih kedalaman research:

| Mode | Kapan dipakai | Pemeriksaan minimum | Output |
|---|---|---|---|
| `flash` | Format ulang, koreksi kecil, fakta sudah terverifikasi user, tidak ada klaim baru | Pastikan tidak ada kontradiksi; jangan menambah fakta | Versi revisi + perubahan |
| `quick` | Topik jelas, sumber memadai, berita tidak breaking | Klaim kritis utama + source check | Draft akurat ringkas |
| `breaking` | Peristiwa baru, hasil, pengumuman, kasus berkembang, informasi bisa berubah | Klaim kritis + sumber terbaru + koreksi + `as_of`; pisahkan pending | Update + `needs_verification` + `conflicts` |
| `standard` | Berita biasa perlu research | Klaim penting + konteks + sumber independen bila ada | Artikel lengkap |
| `deep` | Investigasi, klaim serius, konflik sumber, dampak tinggi, publishing sensitif | Sumber primer + independen + kronologi + respons pihak + kerugian + review | Draft + claim ledger + batasan + risiko |

Jika tidak pasti, pilih kedalaman lebih hati-hati. Jika klaim serius, ketidakpastian harus ditulis jujur, bukan dihapus demi kecepatan.

## 2. Ekstrak klaim kritis

Jangan meneliti setiap kalimat sama dalam. Buat `critical_claims` berisi klaim yang bisa salah dan memengaruhi pembaca, biasanya 5–10 klaim. Skalakan sesuai risiko.

Prioritaskan klaim berikut:

- **Siapa:** nama, ejaan, panggilan, gelar, jabatan, organisasi, peran, pihak terkait, pelaku, korban, pembicara.
- **Apa:** peristiwa, keputusan, hasil, kebijakan, produk, pengumuman, klaim pihak, dugaan, koreksi.
- **Kapan:** tanggal kejadian, tanggal publikasi, tanggal pernyataan, kronologi, `as_of`, `accessed_at`, `updated_at`.
- **Di mana:** lokasi, institusi, kota, negara, venue, jurisdiksi, platform.
- **Berapa:** skor, jumlah, nominal, persentase, perkiraan, rasio, unit, periode, kenaikan/turun, perbandingan.
- **Mengapa / bagaimana:** sebab-akibat, mekanisme, konteks, dampak, syarat, status kasus.
- **Kutipan:** kata verbatim, pembicara, konteks, apakah diedit/dipotong/diterjemahkan.
- **Status:** dituduh, diduga, dilaporkan, diklaim, diselidiki, diadili, disetujui, ditolak, membantah, terkonfirmasi, selesai, match state.
- **Klaim serius:** hukum, kriminal, medis, kesehatan, keuangan, politik, keagamaan, SARA, anak di bawah umur, korban, kerugian, pencemaran nama baik, keselamatan, sains berdampak luas.
- **Klaim yang menentukan judul/lead** dan klaim baru akibat koreksi user.

Untuk tiap klaim kritis, catat:

```text
claim_id:
claim_text:
claim_type:
importance:
verification_status:
source_ids:
evidence:
confidence:
checks:
caveat:
correction:
```

## 3. Rencana research terarah

```yaml
research_plan:
  current_date_or_as_of: ""
  event_date: ""
  output_deadline_or_urgency: ""
  critical_claims: []
  claims_to_skip: []          # opsional, tidak mengubah kesimpulan
  sources_already_available: []
  sources_to_check: []        # official | primary | reputable | independent
  queries: []                 # presisi, satu tujuan per query
  alternate_queries: []       # alias nama, nama resmi, bahasa, lokasi
  already_verified_reusable: []
  conflicts_to_resolve: []
  unknowns: []
  stop_when: []
```

### Query yang efektif

Gunakan kombinasi bila relevan:

```text
[nama resmi] [peristiwa] [tanggal] [lokasi] [kata kunci spesifik]
[nama alias] [pengumuman] [sumber resmi]
[nama pihak] [klarifikasi] [klaim]
[peristiwa] [hasil akhir] [tuan rumah] [tim] [kompetisi] [tanggal]
[klaim] fact check [sumber asli]
```

Aturan:

- Cari source original, bukan hanya agregator.
- Buka halaman, periksa konteks, tanggal, penulis, publisher, dan apakah ada koreksi/update.
- Bandingkan apakah dua sumber independen atau sama-sama mengutip sumber pertama.
- Pisahkan sumber pihak terkait (`attributed_claim`) dari verifikasi independen.
- Jangan memakai social media, blog, screenshot, atau kiriman viral sebagai bukti klaim penting tanpa verifikasi silang; perlukan verifikasi independen.
- Jika query gagal dua kali, ubah query, source, method, atau asumsi; jangan mengulang identik.
- Jika websearch tidak tersedia atau error, jangan berlagak riset selesai; pakai source user, check source yang ada, output `not_checked`, atau tanya pengguna.

### Pemeriksaan paralel

Bila tools memungkinkan, jalankan pemeriksaan independen bersamaan, misalnya:

- Cek sumber resmi.
- Cek laporan independen kredibel.
- Cari koreksi, update, clarification, atau bantahan.
- Cek kronologi dan angka.
- Cek kutipan + konteks.
- Cek nama + jabatan.
- Cek source original.

Jangan paralelkan langkah yang bergantung pada URL/source ID yang belum ditemukan. Gunakan `Promise.allSettled` di Code Mode bila tools tersedia dan perlu script; jangan memanggil tool yang tidak ada. Satu source gagal tidak boleh membatalkan source lain; kumpulkan hasil dan lanjutkan versi aman.

## 4. Hierarki source + quality check

Urutan preferensi:

1. **Source primer:** pernyataan langsung, rekaman, transkrip, dokumen, data, komunikasi resmi yang diberikan pengguna.
2. **Source resmi:** pemerintah, pengadilan, lembaga, klub, perusahaan, institusi, regulator, laboratorium, dataset resmi, siaran pers resmi (tetap pernyataan pihak terkait).
3. **Penerbit independen kuat:** reporting original, verifikasi, penelitian, audit, jurnalisme terpercaya.
4. **Source sekunder:** ringkasan atau pelaporan yang mengutip source lain; trace ke source original.
5. **Source lemah:** social media, kiriman viral, blog, agregator, screenshot, anonim, klaim forwarded; hanya petunjuk awal.

Untuk tiap source, nilai:

```text
relevance: klaim spesifik apa yang benar-benar didukung?
directness: eksplisit, dikutip, konteks, inference, atau hanya petunjuk?
authority: siapa pembuat source + wewenangnya?
independence: independent | first_party | syndicated | shared_original | unknown
recency: published_at + updated_at + event_date + accessed_at
accuracy_history: conflicts | corrections | context | unknown
scope: apa batasan source?
```

### Threshold verification

- **`verified`:** source eksplisit mendukung klaim; konteks cocok; pemeriksaan dasar selesai; tidak ada konflik kuat yang belum dijawab.
- **`verified` dengan satu source kuat:** boleh bila tidak ada source independen lain; tulis `single_source`, jangan pura-pura konsensus.
- **Klaim kritis:** butuh source memadai; source resmi + independen dicari jika memungkinkan; klaim serius perlu lebih ketat.
- **`attributed_claim`:** source menunjukkan siapa mengatakan, tetapi klaim itu sendiri belum independent verification; tulis “menurut X”, bukan sebagai kenyataan.
- **`inference`:** kesimpulan dari bukti; tulis dasar + ketidakpastian; jangan menyebutnya quote/pernyataan.
- **`unverified` / `not_checked`:** jangan presentasikan sebagai kenyataan; tulis `[PERLU VERIFIKASI]` atau label hati-hati.
- **`contradicted`:** source kuat membantah; koreksi klaim + jangan menyisakan versi lama.
- **`conflict`:** source kredibel bertentangan; sajikan versi + source + apa yang perlu konfirmasi; pilih versi lebih kuat hanya jika ada basis + catatan.
- **Kutipan `verified`:** verbatim + pembicara + konteks + source + apakah translation/editing; jangan merapikan kutipan.
- **Angka `verified`:** nilai + unit + denominator + periode + waktu + sumber + pembulatan/perkiraan + perbandingan + apakah kalkulasi sendiri.

## 5. Freshness + match state + koreksi

Untuk berita aktual:

- Pisahkan `event_date`, `published_at`, `updated_at`, `accessed_at`, `as_of`.
- Cari pembaruan terbaru yang relevan, terutama bila user bertanya “hari ini”, “breaking”, skor, hasil, klasemen, harga, kebijakan, kasus, atau pengumuman.
- Jangan menganggap artikel pertama = artikel terbaru. Cari koreksi, clarification, retraction, update, sanggahan, respons.
- Tandai `event_state` atau `match_state`, misalnya `scheduled`, `kickoff`, `first_half`, `halftime`, `second_half`, `full_time`, `extra_time`, `penalties`, `postponed`, `cancelled`, `updated`, `corrected`, `final`, `provisional`, `unknown`.
- Hasil babak pertama ≠ hasil akhir. Skor sementara ≠ skor final. Klasemen provisional ≠ klasemen final. Prediksi ≠ hasil. Press release ≠ verifikasi independen.
- Jika informasi berubah, simpan `corrections`, `correction_reason`, `updated_at`, dan source koreksi bila diketahui. Jangan mengarang timestamp.

### Koreksi user

1. Koreksi terbaru user mengganti klaim lama dalam percakapan.
2. Cari semua kontradiksi di judul, lead, isi, ringkasan, SEO, kronologi, kutipan, caption, `claim_ledger`, `sources`, `notes_for_editor`, dan `corrections`.
3. Revisi hanya bagian terdampak + klaim turunannya; verifikasi ulang klaim terkait bila perlu.
4. Hapus klaim lama; jangan tinggal “tadi 0-1 kini 0-3” jika versi akhir diminta. Gunakan format koreksi hanya jika user meminta koreksi transparan atau artikel sudah published.
5. Jangan menambah klaim baru di luar koreksi tanpa verifikasi.
6. Re-run scan konsistensi + `scripts/check_article.py` bila output disimpan sebagai file.

## 6. Smart classification

- Pilih satu kategori utama dari `taxonomy.md`; tambahkan subkategori + secondary category hanya bila relevan.
- Buat 3–8 tag spesifik untuk artikel penuh; lebih sedikit untuk artikel pendek.
- Klasifikasikan `article_type`, `urgency`, `region`, `audience`, `language`, `sensitivity`, `classification_reason`, `category_confidence`.
- Deteksi kategori silang tanpa memaksakan. Pilih `category_confidence: low` + alasan jika ambigu; jangan mengarang kategori.
- `keywords`/SEO dipisahkan dari `tags`; tidak menambah klaim.
- Jika platform punya schema wajib, match schema setelah accuracy; jangan mengarang field.
- Nama diri tidak diterjemahkan; kategori default Bahasa Indonesia bila platform tidak menentukan.

## 7. Struktur output paling cepat yang tetap lengkap

Untuk **artikel ringkas**:

```text
Judul akurat
Lead berisi hal paling penting
2–5 poin fakta kunci
Konteks singkat
Ketidakpastian / hal pending bila penting
Sumber
```

Untuk **artikel penuh**, tambahkan nut graph, kronologi, konteks, dampak, reaksi, sisi relevan, hal yang belum diketahui, klasifikasi, SEO, koreksi, claim ledger.

Untuk **WhatsApp**, hapus YAML + komentar internal + Markdown web; pakai `*`, `_`, `•`, `1.`, raw URL, dan format `references/output-formats.md`.

Untuk **edit koreksi**, output versi revisi + perubahan penting + klaim dihapus/diperbaiki + `[PERLU VERIFIKASI]` + sumber + `corrections`.

Jangan menambahkan rekomendasi publishing, SEO, angle, checklist panjang, atau konteks opsional jika user hanya meminta siap copy-paste.

## 8. Scan akhir konsistensi

Scan semua bagian. Tidak ada perbedaan antara:

- `title` ↔ lead ↔ body ↔ `summary` ↔ `lead` frontmatter ↔ `seo_title` ↔ `seo_description` ↔ `keywords`.
- Skor ↔ pencetak ↔ menit ↔ home/away ↔ match state ↔ kronologi.
- Nama ↔ ejaan ↔ gelar ↔ jabatan ↔ organisasi.
- Tanggal ↔ waktu ↔ zona ↔ kronologi ↔ `as_of`.
- Angka ↔ unit ↔ periode ↔ perbandingan ↔ pembulatan.
- Kutipan ↔ pembicara ↔ konteks ↔ source.
- `claim_ledger` ↔ sumber ↔ artikel.
- Klaim lama ↔ klaim baru ↔ `corrections`.
- Klasifikasi ↔ konten.
- `verification_status` ↔ checks yang benar-benar dilakukan.

Pemeriksaan mekanis script tidak membuktikan kebenaran fakta; dia hanya menemukan field hilang, placeholder, sumber kosong, konflik status ringan, kontradiksi pola, atau format salah. Verifikasi manusia tetap diperlukan.

## 9. Quality scorecard

Skor hanya checklist, bukan angka “akurasi palsu”.

### Hard gates (wajib)

- Tidak ada klaim palsu, kutipan palsu, source palsu, URL palsu, statistik palsu, gambar palsu, kredit palsu, byline palsu.
- Tidak ada kontradiksi klaim lama/baru atau antar bagian.
- Klaim kritis `verified`, `attributed_claim`, `unverified`, `not_checked`, `contradicted`, `conflict`, `inference`, atau `opini`, tidak dipresentasikan lebih kuat dari statusnya.
- Angka, nama, jabatan, tanggal, lokasi, kronologi, kutipan, status kasus, dan klaim serius dicek atau ditandai.
- Ketidakpastian tetap ada.
- Etika, privasi, kerugian, pencemaran nama baik, hak cipta, SARA, anak di bawah umur, klaim medis/hukum/keuangan diperiksa.
- Output format dan schema sesuai permintaan.

### Kualitas

- Lead kuat dan akurat; judul tidak clickbait; konteks + dampak + reaksi + pihak relevan; sumber traceable + recency + independence; kronologi; klasifikasi; bahasa ringkas; panjang sesuai permintaan; verifikasi manusia siap.

## 10. Checklist per jenis

### Sports match

- Orientasi skor: `[tim tuan rumah] [skor tuan rumah]-[skor tamu] [tim tamu]` atau notasi yang dijelaskan; jangan membalik.
- `Persib 0-3 Lion City` berarti Persib 0, Lion City 3; bukan Lion City kalah 0-3.
- Tuan rumah vs tandang; lokasi vs venue; kickoff vs match state; zona waktu.
- `first_half`, `halftime`, `second_half`, `full_time`, `extra_time`, `penalties`, `provisional`, `final`, `correction`.
- Hasil akhir + skor per babak jika ada; skor babak pertama tidak tersisa sebagai klaim aktif jika hasil akhir sudah koreksi.
- Pencetak + assist + menit + tim + cara gol bila di source; jangan membuat.
- Lineup, substitusi, kartu, cedera, peluang, rekor hanya bila di source.
- Kompetisi nama resmi + musim + stage + grup; user menyebut “Piala AFC” tetapi source menyebut ajang lain → koreksi hati-hati, jangan memaksakan.
- Klasemen `provisional` + matchday + waktu `as_of`; poin + selisih gol + posisi hanya jika di source + tidak basi.
- Respons tim + pelatih + kapten hanya jika kutipan exact + konteks.

### Breaking + koreksi

- `match_state`/`event_state`, `as_of`, sumber terbaru, pembaruan, `corrections`, hal pending, versi sebelum/sesudah bila format koreksi.

### Politik + hukum

- Status kasus: klaim, dugaan, dituduh, diselidiki, ditangkap, dijerat, diadili, divonis, membantah, menolak, mengkonfirmasi.
- Jangan menyebut bersalah sebelum putusan/proses memadai; presunsi; pihak relevan diberi kesempatan menanggapi; privasi + kerugian.
- Sumber resmi + pihak terkait + independen; hukum sesuai jurisdiksi + tanggal.

### Medis + sains + keuangan + teknologi

- Medis: diagnosis, pengobatan, obat, vaksin, risiko, sumber klinis; bukan nasihat medis.
- Sains/teknologi: versi, tanggal, metode, sampel, keterbatasan, replikasi, sumber original, bukan iklan.
- Keuangan: mata uang, unit, periode, perkiraan, sumber data, kondisi, bukan jaminan investasi.
- Press release: ditandai pernyataan pihak terkait; tidak independent verification.

### Kutipan + feature + investigasi

- Kutipan verbatim + konteks + atribusi; tidak membuat wawancara; rekonstruksi ditandai; bukti vs klaim vs inference vs kausalitas; hambatan verifikasi; respons pihak.

## 11. Failure modes

| Kondisi | Tindakan |
|---|---|
| Source tidak bisa dibuka | Coba source original / query berbeda sekali; lalu `not_checked` atau `[PERLU VERIFIKASI]`; jangan mengarang |
| Websearch error | Gunakan source user + source yang benar-benar tersedia; state batasan; jangan mengklaim web research |
| Klaim bertentangan | `conflict`; sajikan source + perbedaan; pilih hanya jika source lebih kuat + katakan kenapa |
| Klaim serius source lemah | Hati-hati `attributed_claim` atau jangan terbitkan; perlukan source kuat + review |
| Kutipan tidak exact | Jadikan parafrase attributed atau `[KUTIPAN PERLU DICOCOKKAN]`; jangan memperbaiki isi kutipan |
| User memberi koreksi | Terapkan koreksi; hapus klaim konflik; re-check; `corrections` |
| Output panjang vs waktu | Prioritaskan klaim kritis + short accurate version; tandai hal pending; jangan pura-pura full verification |
| Format WhatsApp | Convert syntax; output hanya pesan jika user meminta; pertahankan ketidakpastian + sumber |
