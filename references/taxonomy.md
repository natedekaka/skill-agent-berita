# Taksonomi Berita

Gunakan taksonomi ini untuk klasifikasi otomatis. Jika platform atau redaksi punya kategori wajib, match schema platform tanpa menambah klaim. Jika tidak ada kategori pas, pilih kategori terdekat + tag spesifik, atau tandai `category_confidence: low`; jangan membuat kategori baru hanya untuk satu artikel kecuali pengguna meminta.

## Kategori utama yang disarankan

| Kategori | Contoh ruang lingkup | Contoh subkategori |
|---|---|---|
| Politik | Pemerintahan, pemilu, partai, legislatif, eksekutif, pemerintahan daerah, kebijakan, hubungan internasional politik | Pemilu, Legislatif, Eksekutif, Pemerintahan Daerah, Kebijakan, Partai |
| Hukum | Hukum, peradilan, hukum pidana, hukum perdata, regulasi, legal update, aduan, koreksi hukum | Pidana, Perdata, TUN, Konstitusi, Regulasi, Peradilan, Hukum Bisnis |
| Kriminal | Kejahatan, penyelidikan, penangkapan, persidangan, keamanan, ketertiban, kerusuhan, kebakaran kriminal | Kejahatan, Penyelidikan, Keamanan, Kerusuhan, Kejahatan Siber, Kejahatan Jalan Raya |
| Ekonomi | Ekonomi makro, kebijakan ekonomi, perdagangan, inflasi, ketenagakerjaan, UMKM, pasar, produksi | Makro, UMKM, Pasar, Ketenagakerjaan, Perdagangan, Pertanian, Industri |
| Bisnis | Perusahaan, pengusaha, merger, akuisisi, ritel, konsumen, industri, CSR | Perusahaan, Ritel, Konsumen, Industri, Startup, Korporasi |
| Keuangan | Bank, pasar modal, saham, obligasi, kripto, investasi, fiskal, pajak, keuangan pribadi, kerugian, donasi | Bank, Saham, Pajak, Fiskal, Investasi, Asuransi, Fintech |
| Teknologi | AI, perangkat lunak, perangkat keras, internet, siber, startup, inovasi, digital, data, telekomunikasi | AI, Keamanan Siber, Perangkat Lunak, Perangkat Keras, Startup, Telekomunikasi, Data |
| Sains | Riset, penelitian, sains, matematika, fisika, kimia, biologi, astronomi, iklim | Riset, Astronomi, Lingkungan Sains, Kedokteran Sains, Matematika, Fisika |
| Kesehatan | Kesehatan publik, penyakit, rumah sakit, obat, vaksin, kesehatan mental, gizi, layanan medis | Penyakit, Rumah Sakit, Obat, Vaksin, Kesehatan Mental, Gizi, Kesehatan Ibu Anak |
| Pendidikan | Sekolah, kampus, guru, siswa, kurikulum, ujian, beasiswa, pendidikan tinggi, penelitian pendidikan | Sekolah, Kampus, Kurikulum, Ujian, Beasiswa, Guru, Pendidikan Anak |
| Lingkungan | Lingkungan, iklim, bencana alam, pencemaran, sampah, energi, konservasi, air, udara, laut | Iklim, Bencana, Pencemaran, Energi, Konservasi, Sampah, Ketahanan Pangan |
| Sosial | Kemasyarakatan, keluarga, pekerja, ketenagakerjaan sosial, bantuan, pemberdayaan, kerusakan sosial, isu sosial | Keluarga, Pekerja, Bantuan, Pemuda, Kemasyarakatan, Kerusakan Sosial |
| Kemasyarakatan | Isu lokal masyarakat, gotong royong, kerja sama masyarakat, advokasi, pelayanan publik | Layanan Publik, Gotong Royong, Advokasi, Kerja Sama |
| Budaya | Seni, musik, film, sastra, teater, tradisi, bahasa, warisan budaya, desain | Seni, Musik, Film, Sastra, Teater, Bahasa, Warisan |
| Humaniora | Filsafat, sejarah, agama, antropologi, sosiologi, kajian budaya, etika, karya tulis | Sejarah, Filsafat, Agama, Antropologi, Etika |
| Agama | Agama, ibadah, keagamaan, tokoh agama, kerukunan, pendidikan agama, kegiatan keagamaan | Kerukunan, Ibadah, Pendidikan Agama, Keagamaan, Tokoh Agama |
| Olahraga | Olahraga, atlet, kompetisi, liga, tim, pelatih, prestasi, pembinaan olahraga | Sepak Bola, Bulu Tangkis, Basket, Atletik, Esport, Pembinaan |
| Hiburan | Hiburan, selebritas, film, musik, televisi, streaming, acara, pameran, buku | Film, Musik, Televisi, Streaming, Selebritas, Acara |
| Gaya Hidup | Gaya hidup, keluarga, relasi, produktivitas, kecantikan, mode, perjalanan ringan, hobi | Keluarga, Mode, Kecantikan, Produktivitas, Hobi |
| Kuliner | Makanan, minuman, restoran, kuliner lokal, resep, ketahanan pangan | Restoran, Resep, Kuliner Lokal, Makanan, Minuman |
| Wisata | Pariwisata, destinasi, event, hotel, transportasi wisata, UMKM wisata, budaya wisata | Destinasi, Event, Hotel, Transportasi, Wisata Lokal |
| Otomotif | Kendaraan, mobil, motor, transportasi, regulasi otomotif, safety, EV, industri otomotif | Mobil, Motor, Transportasi, Keselamatan, EV, Industri Otomotif |
| Properti | Properti, rumah, tanah, konstruksi, perumahan, kos, investasi properti, perizinan | Perumahan, Tanah, Konstruksi, Investasi, Kos, Perizinan |
| Nasional | Berita nasional lintas kategori yang penting di seluruh Indonesia | Nusantara, Kebijakan, Sosial, Ekonomi, Politik |
| Internasional | Berita luar negeri, hubungan internasional, global, perang, diplomasi, ekonomi global | Asia, Eropa, Amerika, Afrika, Oseania, Global |
| Daerah | Berita lokal/regional di kabupaten, kota, provinsi, atau wilayah tertentu | Jawa, Sumatra, Kalimantan, Sulawesi, Papua, Bali, Nusa Tenggara |
| Opini | Opini, kolom, komentar, pendapat, kritik, pandangan, tanggapan | Opini Politik, Opini Ekonomi, Kritik Budaya, Tanggapan |
| Analisis | Analisis fakta, isu, kebijakan, data, konteks, skenario, evaluasi | Kebijakan, Data, Politik, Ekonomi, Hukum |
| Feature | Feature human interest, kronologi, profil, cerita panjang, rekonstruksi, visual storytelling | Human Interest, Profil, Kronologi, Feature Lingkungan |
| Investigasi | Investigasi mendalam, audit, temuan, kasus, investigasi data, investigasi lapangan | Korupsi, Kesehatan, Lingkungan, Politik, Ekonomi, Kriminal |
| Profil | Profil tokoh, organisasi, komunitas, tempat, karya, perjalanan, potret | Tokoh, Organisasi, Komunitas, Pelaku Bisnis, Seniman |
| Wawancara | Wawancara narasumber, pemimpin, ahli, korban, pelaku, komunitas, responden | Ahli, Pemimpin, Korban, Komunitas, Pelaku Bisnis |
| Press Release | Pengumuman resmi, siaran pers, pernyataan perusahaan, acara, produk, CSR, penghargaan | Perusahaan, Acara, Produk, CSR, Penghargaan |
| Fact Check | Pemeriksaan klaim, hoaks, pencegahan disinformasi, verifikasi, klarifikasi | Politik, Kesehatan, Sosial, Ekonomi, Viral |
| Breaking News | Berita breaking, peristiwa baru, pembaruan cepat, insiden | Breaking, Pembaruan, Insiden, Emergency |

Tidak semua kategori harus diaktifkan. Untuk versi pertama, pilih 10–15 kategori inti.

### Kategori inti minimum

```text
Politik
Hukum
Kriminal
Ekonomi
Bisnis
Keuangan
Teknologi
Sains
Kesehatan
Pendidikan
Lingkungan
Sosial
Budaya
Olahraga
Internasional
Nasional
Daerah
Opini
Analisis
Feature
Investigasi
Press Release
Fact Check
Breaking News
```

## Jenis berita / article_type

```text
straight_news
breaking
update
correction
feature
investigation
analysis
opinion
explainer
profile
interview
kronologi
press_release
fact_check
review
preview
recap
obituary
speech_release
```

Gunakan `correction` jika artikel itu sendiri berisi koreksi; `update` jika memuat perkembangan baru; `kronologi` jika fokusnya urutan peristiwa. Jangan menandai `investigation` jika hanya ringkasan berita.

## Urgensi

```text
breaking
penting
biasa
evergreen
follow_up
```

- **breaking:** peristiwa baru atau pembaruan cepat; tetap perlu verifikasi.
- **penting:** dampak besar atau relevansi tinggi.
- **biasa:** tidak mendesak.
- **evergreen:** tetap relevan dalam waktu lama.
- **follow_up:** pembaruan atas peristiwa sebelumnya.

Urgensi tidak mengubah standar akurasi. Breaking news tidak boleh memakai klaim lebih lemah hanya karena cepat.

## Wilayah / region

Klasifikasi bila relevan:

```text
Indonesia
Internasional
[nama provinsi]
[nama kabupaten/kota]
[nama kota]
[nama negara]
```

Jangan menambah lokasi spesifik jika sumber tidak menyebutnya. Pisahkan `region` dari `location` dalam event jika schema memerlukan. Jangan memakai lokasi pribadi narasumber tanpa perlunya.

## Target pembaca / audience

```text
umum
pembaca_lokal
pembaca_nasional
profesional
pemerintah
pejabat
pengusaha
umkm
pelajar
mahasiswa
guru
orang_tua
komunitas
investor
konsumen
ahli
```

Pilih satu atau lebih. Jangan membuat target pembaca palsu. Jika tidak jelas, pilih `umum` dengan confidence rendah.

## Bahasa

```text
id
en
jv
su
... kode bahasa yang sesuai permintaan
```

Default `id`. Bahasa output bisa dipilih pengguna; klasifikasi `language` harus mengikuti artikel, bukan bahasa permintaan jika berbeda.

## Sensitivitas

Tandai bila relevan:

```text
normal
legal
defamation
privacy
medical
financial
political
religious
ethnicity
sara
minors
victim
crime
self_harm
violence
disaster
conflict
copyright
ai_disclosure
sensitive
```

Sensitivitas tidak menghalangi pemberitaan yang penting, tetapi menaikkan standar verifikasi, pengurangan kerugian, review, konteks, dan persetujuan.

## Confidence

```yaml
category_confidence: high    # topik jelas dan cocok kategori
category_confidence: medium  # perlu konteks atau kategori silang
category_confidence: low     # topik ambigu atau kategori tidak pas
```

Beri `classification_reason` singkat. Jika ada kategori silang, pilih kategori utama dan sebut kategori kedua di `subcategory`, tag, atau `secondary_categories` bila schema memungkinkan.

## Tag

- 3–8 tag untuk artikel penuh; lebih sedikit jika artikel singkat.
- Tag harus spesifik: nama tokoh, institusi, lokasi, peristiwa, isu, kebijakan, produk, atau konsep.
- Gunakan ejaan konsisten.
- Jangan memakai tag kategori generik berulang.
- Jangan memakai tag yang mengandung klaim tidak terverifikasi.
- Jangan memakai data pribadi atau identitas sensitif tanpa perlunya.
- Bahasa Indonesia default; nama diri tidak diterjemahkan.
- Tag tidak menggantikan kategori.

Contoh placeholder, bukan klaim fakta:

```yaml
category: Teknologi
subcategory: Artificial Intelligence
tags:
  - AI
  - pendidikan
  - verifikasi berita
  - OpenCode
article_type: explainer
urgency: biasa
region: Indonesia
audience: umum
language: id
sensitivity:
  - ai_disclosure
classification_reason: Topik membahas penggunaan AI untuk membuat berita.
category_confidence: high
```

## SEO keyword

Pisahkan `keywords` dari `tags`. Keyword harus natural dan didukung konten. Utamakan satu topik utama + kata kunci pendukung, bukan daftar kata yang dipaksakan. Jangan memakai keyword yang mengarah ke klaim palsu atau judul menyesatkan.

Saran field:

```yaml
seo_title: ""
seo_description: ""
slug: ""
keywords: []
```
