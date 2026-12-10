# Kebijakan Sumber dan Verifikasi

## Prinsip

Kualitas berita bergantung pada sumber, bukan pada kelancaran kalimat. Jangan membuat kenyataan. Jangan memakai ingatan model, tebakan, sitasi halusinasi, URL palsu, kutipan rekayasa, atau sumber yang tidak benar-benar diakses sebagai bukti.

Setiap klaim penting harus memiliki salah satu:

- Sumber yang diberikan pengguna dan bisa dilacak.
- Sumber yang benar-benar diakses dan diperiksa.
- Atribusi eksplisit kepada pihak yang mengatakan klaim, dengan statusnya dijaga hati-hati.
- Label `[PERLU VERIFIKASI]`.
- Label bahwa informasi belum diketahui atau belum dapat diverifikasi.

Jika tidak ada sumber, jangan membuat berita faktual lengkap seolah-olah terverifikasi. Hasilkan draft kerangka, pertanyaan verifikasi, atau artikel berlabel `needs_verification`, sesuai permintaan pengguna.

## Hierarki sumber

### 1. Sumber primer / sumber utama

Contoh bila relevan:

- Pernyataan langsung narasumber dari rekaman, transkrip, wawancara, atau komunikasi yang diberikan pengguna.
- Dokumen resmi.
- Putusan pengadilan.
- Regulasi, peraturan, undang-undang, keputusan pemerintah.
- Keputusan atau laporan pengadilan disiplin, audit, komisi, lembaga pengawas.
- Dataset asli dari sumber yang kredibel.
- Statistik resmi.
- Foto, video, atau rekaman original.
- Siaran pers resmi, dengan jelas dilabeli sebagai pernyataan pihak terkait, bukan verifikasi independen.
- Pernyataan pihak terkait secara langsung.

Sumber primer tetap perlu diperiksa konteks, kebenaran, kelengkapan, dan kepentingan pihak. Sumber resmi tidak selalu berarti semua klaimnya terbukti.

### 2. Sumber independen kredibel

Contoh:

- Lembaga penelitian independen.
- Penelitian akademik dengan metode dan peer review bila relevan.
- Audit independen.
- Verifikasi fact-check kredibel.
- Laporan redaksi kredibel.
- Pengujian atau pengukuran independen.
- Dokumentasi teknis resmi untuk klaim teknis, dengan versi dan tanggal diperiksa.

Periksa kepentingan, metode, konflik kepentingan, batasan, dan apakah sumber mengutip sumber primer.

### 3. Sumber sekunder

Contoh:

- Artikel berita.
- Ringkasan resmi.
- Laporan kajian.
- Dokumentasi sekunder.

Gunakan sumber aslinya bila tersedia. Jangan menganggap artikel media lain berarti fakta independen jika media itu hanya mengutip sumber pertama. Periksa apakah ada informasi baru atau verifikasi tambahan.

### 4. Sumber lemah / petunjuk awal

Contoh:

- Postingan sosial media.
- Kiriman viral.
- Screenshot tanpa konteks.
- Blog anonim.
- Klaim agregator.
- Klaim forwarded.
- Video tanpa verifikasi.
- Sumber anonim.
- Sumber yang tidak bisa diakses.

Sumber ini bisa memicu research, tetapi bukan bukti cukup untuk klaim penting. Periksa sumber original, metadata bila sesuai, konteks, kepentingan, dan verifikasi independen. Beri label ketidakpastian atau jangan dipakai.

## Klasifikasi klaim

### Klaim ringan

Contoh format acara, jadwal, lokasi event yang diberikan pihak terkait, informasi kontak, ringkasan tanpa klaim serius. Tetap pastikan tidak menambah fakta.

### Klaim penting

Memengaruhi pemahaman utama pembaca atau keputusan mereka. Wajib didukung sumber kuat atau atribusi klaim yang jujur.

### Klaim serius

Melibatkan:

- Kriminal, hukum, korupsi, pelanggaran, dugaan pelaku, korban, penyidikan, penahanan, persidangan, vonis.
- Pencemaran nama baik, martabat, reputasi, privasi, hubungan pribadi.
- Kesehatan, penyakit, obat, produk makanan, keselamatan, evakuasi.
- Keuangan, kerugian, kerugian negara, investasi, penipuan, sanksi.
- Politik, pemerintahan, kebijakan, konflik, keamanan, militer.
- SARA, agama, etnis, ras, gender, orientasi, disabilitas.
- Anak di bawah umur, korban, pihak lemah.
- Klaim sains/teknologi yang berdampak luas.
- Klaim medis atau hukum yang bisa memengaruhi perilaku.

Untuk klaim serius, perlukan bukti memadai, status kasus yang akurat, konteks, atribusi, kesempatan menanggapi bila relevan, dan review editor. Jika tidak cukup, tulis hati-hati sebagai klaim/dugaan atau jangan tulis.

## Status kasus

Jangan mengaburkan tingkat pembuktian. Bedakan minimal:

- **Diduga:** belum terbukti.
- **Dituduh:** ada tuduhan, belum terbukti.
- **Dilaporkan:** ada laporan, belum tentu terkonfirmasi independen.
- **Diklaim oleh [pihak]:** klaim pihak terkait.
- **Menurut [sumber], [klaim].**
- **Diselidiki:** proses penyelidikan.
- **Ditangkap:** peristiwa penangkapan, bukan otomatis bersalah.
- **Dijerat / diadili:** proses hukum, bukan otomatis bersalah.
- **Divonis / terpaksa / terbukti** hanya jika didukung putusan atau sumber yang sesuai.
- **Membantah / menolak klaim.**
- **Mengkonfirmasi.**
- **Mengatakan.**

Gunakan istilah hukum dengan hati-hati. Jangan mengganti “dituduh” dengan “melakukan”, “diduga” dengan “terbukti”, atau “dilaporkan” dengan “terkonfirmasi”.

## Rekaman sumber

Untuk tiap sumber, rekam bila tersedia:

```yaml
title: ""
publisher: ""
author: ""
url: ""
published_at: ""
accessed_at: ""
event_date: ""
type: "primary|official|reputable|secondary|press_release|social|unknown"
quote_used: false
quote_text: ""
quote_context: ""
claims_supported:
  - ""
claims_not_supported:
  - ""
notes: ""
```

Jika output singkat, minimal pertahankan sumber, publisher, URL bila ada, tanggal bila ada, dan klaim apa yang didukungnya. Jangan mengarang field kosong. Gunakan `""`, `[PERLU VERIFIKASI]`, atau `unknown`, sesuai konteks; hindari placeholder yang bisa tertinggal di versi publishing.

## Verifikasi kutipan

Sebelum menggunakan kutipan langsung:

- Cocokkan kata per kata dengan transkrip, audio, video, rekaman, wawancara, dokumen, atau sumber yang diberikan.
- Periksa pembicara.
- Periksa konteks sebelum dan sesudah kutipan.
- Periksa apakah kutipan mengutip kutipan lain.
- Periksa apakah kalimat diedit, diringkas, diterjemahkan, atau salah transkripsi.
- Periksa apakah kutipan diambil dari sumber satir, fiksi, contoh, kutipan kutipan, atau pernyataan lama.
- Periksa apakah kutipan bisa menyesatkan jika konteks dihilangkan.

Jangan membuat kutipan. Jangan memakai kutipan yang hanya “mirip”. Jangan memperbaiki grammar di dalam tanda kutip tanpa kaidah kutipan editing yang jelas. Jika tidak yakin, jadikan parafrase attributed atau tandai `[KUTIPAN PERLU DICOCOKKAN]`.

## Verifikasi angka

Periksa:

- Sumber angka.
- Tanggal data.
- Satuan.
- Denominator.
- Pembulatan.
- Basis perbandingan.
- Periode.
- Kumulatif vs harian/mingguan/bulanan/tahunan.
- Nilai vs perubahan.
- Perkiraan vs realisasi.
- Konversi.
- Klaim “naik/turun” vs persentase vs poin persentase.
- Apakah angka hanya klaim pihak terkait.

Jangan menghitung kesimpulan baru seolah-olah itu angka resmi. Jika menghitung sendiri, tulis dasar perhitungan dan tandai bahwa ini kalkulasi dari data sumber. Jangan membuat angka.

## Kronologi dan verifikasi silang

- Buat kronologi terpisah dari analisis.
- Bedakan tanggal kejadian, tanggal dilaporkan, tanggal diumumkan, tanggal diperiksa, dan tanggal publishing.
- Cari sumber independen untuk klaim penting bila memungkinkan.
- Jika hanya ada satu sumber, katakan itu jujur.
- Jika sumber berbeda, jangan memilih versi paling dramatis; jelaskan perbedaan dan batas verifikasi.
- Jangan menganggap sumber dari organisasi terkait independen jika mereka saling mengutip.
- Periksa apakah ada pembaruan, koreksi, sanggahan, bantahan, konteks, atau putusan terbaru.
- Periksa halaman archive, timestamp, revision history, atau sumber original bila tersedia dan relevan.
- Jika sesuatu belum bisa diketahui, tulis “hingga penutupan berita ini, ... belum dikonfirmasi” atau `[PERLU VERIFIKASI]`.

## Sumber pihak terkait

- Beri pihak terkait kesempatan menanggapi bila relevan, apalagi untuk klaim serius.
- Jelaskan bahwa pernyataan pihak terkait belum tentu terkonfirmasi independen.
- Periksa siapa berbicara, jabatan, wewenang, kepentingan, dan apakah pernyataan resmi.
- Jangan mengarang sanggahan. Jika pihak tidak dapat dihubungi atau tidak memberi respons, katakan itu bila relevan dan wajar, jangan mengarang penolakan.
- Jangan memakai pernyataan pihak terkait sebagai bukti klaim hukum atau fakta tanpa verifikasi.
- Press release dilabeli sebagai pengumuman pihak terkait.

## Link, sitasi, copyright, gambar

- Jangan membuat URL, DOI, judul, penulis, publisher, tanggal, kredit gambar, atau sumber.
- Periksa link jika tools memungkinkan. Jika tidak, tandai perlu verifikasi.
- Preferensi sitasi pada klaim penting: judul, publisher, penulis bila ada, tanggal bila ada, URL bila ada, tanggal akses bila relevan.
- Jangan mereproduksi artikel berhak cipta secara substansial. Tulis ulang dalam bahasa sendiri, kutip singkat hanya bila pantas, dan beri atribusi. Skill ini bukan nasihat hukum; cek izin platform/redaksi untuk penggunaan konten dan gambar.
- Screenshot halaman web tetap memerlukan hak penggunaan, konteks, kredit, dan pemeriksaan informasi pribadi.
- Sumber publik tidak selalu berarti boleh direpublish. Konten di internet tidak otomatis gratis digunakan.

## Penggunaan AI

- Jangan menulis bahwa riset, wawancara, verifikasi, atau pengecekan dilakukan jika tidak dilakukan.
- Jangan membuat sumber dengan mengingat atau menebak.
- Jangan menulis quote berdasarkan gaya bahasa pihak terkait; quote harus dari sumber.
- Jangan membuat gambar palsu.
- Pisahkan hasil `websearch`/`webfetch`, file lokal, klaim pengguna, dan inferensi.
- Jika diperlukan, tambahkan `ai_disclosure`, misalnya “Draft dibantu AI; perlu verifikasi dan approval editor.”
- Jika platform atau redaksi mewajibkan pengungkapan AI, patuhi.
- Human senior editor tetap pemeriksa akhir.

## Koreksi

Setiap artikel siap punya `corrections` kosong atau berisi koreksi nyata. Jika ada kesalahan setelah publishing:

- Nyatakan apa yang keliru.
- Nyatakan apa yang benar berdasarkan sumber.
- Nyatakan kapan koreksi dibuat.
- Jangan menghapus diam-diam informasi material yang sudah diterbitkan bila transparansi koreksi diperlukan.
- Beri atribusi sumber koreksi.
- Periksa judul, lead, ringkasan, SEO, gambar, dan kutipan agar tidak tetap mengandung klaim lama.
