# Claim Ledger

Claim ledger membuat verifikasi **akurat dan cepat**: setiap klaim penting hanya perlu dicek sekali, source mapping jelas, konflik terlihat, koreksi mudah diterapkan, dan scan akhir bisa menemukan kontradiksi.

## Klaim mana yang perlu masuk ledger?

Wajib untuk klaim penting/kritis, terutama:

- Klaim di judul, lead, ringkasan, SEO, kesimpulan.
- Nama, ejaan, gelar, jabatan, organisasi, peran.
- Siapa berbicara + konteks.
- Kronologi + tanggal + waktu + zona + `as_of`.
- Lokasi + institusi + venue + jurisdiksi.
- Angka + skor + nominal + persentase + unit + periode + perbandingan + perkiraan + pembulatan + kalkulasi.
- Kutipan + konteks + apakah verbatim/edited/translated.
- Hasil pertandingan + match state + pencetak + menit + tim + kompetisi + klasemen.
- Status kasus + klaim pihak + bantahan + respons.
- Klaim kriminal, hukum, medis, kesehatan, keuangan, politik, agama, SARA, anak di bawah umur, korban, kerugian, pencemaran nama baik, keselamatan, sains berdampak luas.
- Klaim yang didukung satu source + klaim yang conflict + klaim yang harus dikoreksi.
- Setiap koreksi user + klaim lama + klaim baru.

Klaim ringan atau kalimat transisi tidak perlu ledger terpisah jika tidak memengaruhi kebenaran. Tidak perlu memasukkan setiap kata.

## Schema

```yaml
claim_ledger:
  - id: c1
    claim: ""                    # kalimat klaim, tidak diubah maknanya
    original_claim: ""           # jika koreksi, klaim versi sebelumnya
    claim_type: fact             # fact | quote | paraphrase | attributed_claim | inference | analysis | opinion | prediction | unknown | correction
    importance: critical         # critical | high | medium | low
    section: ""                  # title | lead | body | summary | seo | kronologi | quote | caption | etc
    verification_status: not_checked
    # verified | attributed_claim | unverified | not_checked | contradicted | conflict | inference | opinion | corrected
    source_ids: []               # id source di `sources`
    source_strength: unknown     # explicit | primary_official | independent | secondary | first_party | weak | unknown
    evidence: ""                 # apa yang source katakan; short excerpt/paraphrase, bukan kutipan panjang
    evidence_location: ""        # halaman/paragraf/baris/timestamp/record, jika diketahui
    confidence: unknown          # high | medium | low | unknown
    checks:
      name_checked: false
      number_checked: false
      date_checked: false
      quote_checked: false
      context_checked: false
      source_opened: false
      source_recency_checked: false
      conflicts_checked: false
      correction_checked: false
    caveat: ""                   # ketidakpastian/keterbatasan/atribusi
    correction: ""               # koreksi yang diterapkan
    correction_reason: ""
    correction_source_id: ""
    needs_verification: []       # apa yang masih perlu dicek
    notes: ""
```

Sources minimal:

```yaml
sources:
  - id: s1
    title: ""
    publisher: ""
    author: ""
    url: ""                      # hanya URL yang benar dan diberikan/ditemukan
    published_at: ""
    updated_at: ""
    accessed_at: ""
    event_date: ""
    type: unknown                # primary | official | reputable | secondary | press_release | social | unknown
    quote_used: false
    claims_supported: []
    claims_not_supported: []
    notes: ""
```

Jangan mengarang `id`, URL, title, publisher, author, date, evidence, page, timestamp, quote, atau checks. Jika field tidak diketahui, kosongkan + `unknown`, atau jangan memasukkannya. `checks.*: true` hanya jika check benar-benar dilakukan.

## Status rules

### `verified`

Semua berikut harus benar bila relevan:

- `source_ids` tidak kosong.
- Source eksplisit mendukung klaim, bukan hanya konteks umum.
- Konteks + scope source cocok.
- `evidence` menunjukkan apa yang didukung.
- Pemeriksaan dasar `checks` selesai.
- Tidak ada konflik kuat yang belum dijawab.
- Klaim tidak lebih kuat daripada source.
- Untuk `quote`: `quote_checked`, `context_checked`, source + speaker checked; exact verbatim.
- Untuk `number`: value + unit + period + basis checked.
- Untuk `name`/`title`: name + organization + title + timing checked.
- Untuk `date`/kronologi: chronology checked.

Jika hanya satu source kuat, tambahkan caveat `single_source`. Jangan pura-pura ada verifikasi silang independen.

### `attributed_claim`

Gunakan jika source menunjukkan siapa mengatakan + klaim tersebut, tetapi klaim itu sendiri belum independent verification. Syaratnya attribution tepat + klaim ditulis sebagai pernyataan pihak, bukan kenyataan. Contoh bentuk: “X mengatakan bahwa …”, bukan “… terjadi”. Untuk press release, `type: press_release` + klaim pihak terkait.

### `unverified`

Gunakan jika source ada tetapi belum cukup, atau klaim belum dipastikan. Tulis `caveat`, `needs_verification`, dan versi artikel hati-hati atau `[PERLU VERIFIKASI]`. Jangan diam-diam hapus klaim serius jika menghapusnya membuat berita menyesatkan; jelaskan ketidakpastian.

### `not_checked`

Gunakan jika belum diperiksa karena source tidak tersedia, tool gagal, scope tidak memungkinkan, atau waktu. Jangan menandai `verified`. Output versi aman + `[PERLU VERIFIKASI]`, atau katakan tidak dapat dipastikan.

### `contradicted`

Gunakan jika source kuat membantah klaim. Koreksi klaim + hapus versi lama di semua bagian. `contradiction_source_id` bisa dicatat di `source_ids`, `correction_source_id`, atau `notes`. Jangan memakai `contradicted` + tetap menampilkan klaim seolah-olah benar.

### `conflict`

Gunakan jika source kredibel bertentangan. Catat source IDs + perbedaan + mana yang lebih kuat + mengapa + apa yang perlu konfirmasi. Jika tidak bisa diselesaikan, output kedua versi + ketidakpastian. Jangan memilih yang paling dramatis. `conflict` ≠ `verified`. Kalau sumber tidak memberi dasar, `unverified`.

### `inference`

Gunakan jika kesimpulan masuk akal dari bukti tetapi tidak eksplisit di source. Wajib `evidence`, dasar inference, `caveat`. Bahasa artikel harus mengatakan “berdasarkan X, kemungkinan …”, “menunjukkan … bila konteksnya …”, “perlu dilihat apakah …”, bukan kutipan atau kenyataan. Jangan membuat inference di judul pasti.

### `opinion`

Gunakan untuk pendapat user, kolom opini, rekomendasi, nilai. Pisahkan fakta pendukung `verified` dari argumen. Jangan menyebut opini `verified`. Opini masih harus patuh etika + tidak menyerang karakter + tidak menyebarkan klaim palsu.

### `corrected`

Gunakan untuk klaim awal yang diperbaiki. Isi `original_claim`, `claim`, `correction`, `correction_reason`, `correction_source_id`, `source_ids`. `verification_status` bisa `corrected`, sementara klaim akhirnya juga punya status verifikasi `verified` bila relevan di field lain. Jangan meninggalkan klaim lama. Jangan mengarang siapa/kapan mengoreksi.

## Claim type vs verification status

- `claim_type`: bentuk klaim.
- `verification_status`: seberapa kuat klaim dibuktikan.
- `confidence`: keyakinan agen, tidak menggantikan bukti.
- `source_strength`: kualitas source, bukan veracity.
- `claim_type: attributed_claim` tidak otomatis `verification_status: verified`.

Contoh hati-hati (bukan klaim fakta):

```yaml
claim_ledger:
  - id: c1
    claim: "X mengatakan Y."
    claim_type: attributed_claim
    importance: high
    verification_status: attributed_claim
    source_ids: [s1]
    evidence: "Source s1 memuat pernyataan X yang memuat klaim Y."
    confidence: high
    checks:
      name_checked: true
      context_checked: true
      source_opened: true
      conflicts_checked: false
    caveat: "Klaim Y itu sendiri belum dikonfirmasi independen."
```

## Konflik + koreksi

### Conflict resolution order

1. Cari source original.
2. Bandingkan scope, tanggal, update, koreksi, konteks, reliability, independence, conflict of interest.
3. Lihat apakah salah satu source mengutip source lain.
4. Cari clarification/koreksi dari pihak yang wajib mengonfirmasi.
5. Jika satu source kuat lebih kuat, pilih versi itu + catat basis.
6. Jika tidak bisa diselesaikan, `conflict` + kedua versi + ketidakpastian.
7. Jangan memilih source hanya karena cocok dengan klaim user.

### Koreksi

```text
original_claim:
corrected_claim:
what_changed:
why_changed:
correction_source:
correction_source_id:
corrected_at:               # hanya jika diketahui
sections_to_update: [title, lead, body, summary, seo, kronologi, sources, claim_ledger, caption]
sections_updated: []
claims_removed: []
claims_to_verify: []
contradictions_remaining: []
```

Saat koreksi:

- User terbaru memiliki prioritas untuk apa yang harus direvisi, tetapi klaim fakta baru tetap perlu verifikasi.
- Koreksi user `Persib kalah 0-3` mengganti `Persib tertinggal 0-1`; klaim aktif hasil akhir harus 0-3, tidak membiarkan hasil babak pertama konflik.
- Revise `claim_ledger`, bukan hanya paragraf.
- Hapus `notes_for_editor`, `keywords`, `seo_title`, `summary`, `lead`, `title`, `corrections` lama yang mengandung klaim kedaluwarsa.
- `corrections` harus jujur: koreksi hanya untuk klaim yang memang diubah, tidak membuat koreksi palsu.
- `updated_at` hanya diisi jika timestamp diketahui/diberikan; jika tidak, `[PERLU VERIFIKASI]` atau kosong.
- Re-run scan + script checker.

## Review kecepatan

Claim ledger selesai ketika:

- Klaim kritis sudah `verified`, `attributed_claim`, `unverified`, `not_checked`, `contradicted`, `conflict`, `inference`, `opinion`, atau `corrected`.
- `needs_verification` hanya berisi hal yang benar-benar masih perlu dicek.
- `conflicts` + `corrections` tidak disembunyikan.
- Tidak ada `verified` palsu hanya agar output terlihat lengkap.
- Scan semua bagian tidak menemukan kontradiksi.
- Format output tidak menyertakan ledger internal di konten siap terbit kecuali user meminta claim ledger.
