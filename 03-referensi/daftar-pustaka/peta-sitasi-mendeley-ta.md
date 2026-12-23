# Peta Migrasi Sitasi & Panduan Mendeley Cite (TA UNSIA)

Dokumen ini menyiapkan tahap lanjutan migrasi dari Zotero ke **Mendeley Reference Manager** dan **Mendeley Cite** sesuai [pedoman-penulisan-ta-unsia-2024.pdf](../../01-administrasi/pedoman-penulisan-ta-unsia-2024.pdf) hlm. 28 (*Daftar Pustaka format IEEE, Mendeley*).

- **Berkas impor utama (disarankan):** `03-referensi/daftar-pustaka/referensi-ta-unsia-mendeley.ris` (37 entri `[1]`–`[37]` terurut, UTF-8 tanpa BOM).
- **Berkas impor alternatif:** `03-referensi/daftar-pustaka/referensi-ta-unsia-mendeley.bib` (37 entri BibTeX terurut).
- **Cakupan sitasi naskah lengkap:** **37/37** referensi unik (termasuk `[36]` Caruana & Niculescu-Mizil 2004 untuk PR-AUC/Brier/Log Loss dan `[37]` Saragih 2024).

## Bagian 1. Langkah Pengerjaan Mandiri di Mendeley & Microsoft Word

1. **Masuk ke Mendeley Reference Manager.** Buka aplikasi yang sudah terpasang, lalu login memakai akun Elsevier/Mendeley pribadi Anda.
2. **Buat koleksi dan impor 37 referensi.** Buat koleksi baru bernama `Tugas Akhir UNSIA`, lalu pilih **Add new → Import library → RIS (*.ris)** dan arahkan ke `03-referensi/daftar-pustaka/referensi-ta-unsia-mendeley.ris`. Seluruh entri membawa tag `TA-UNSIA` dan `Ref-01` s.d. `Ref-37` di kolom *Keywords/Notes* agar mudah dicari tanpa ikut tercetak di gaya IEEE.
3. **Periksa metadata non-jurnal pasca-impor.** Cek sekilas entri `[2]`, `[5]`, `[6]`, `[13]`, `[16]`, `[20]`, `[22]`, `[25]`, `[29]`, `[36]`, dan `[37]` sesuai tabel Bagian 2. Untuk `[2]`, `[5]`, dan `[25]`, pastikan opsi **Institution/Organization** pada kolom penulis aktif agar nama lembaga tidak terpecah seperti nama orang.
4. **Lampirkan PDF lokal (opsional untuk arsip).** Tersedia **35 berkas PDF lokal** yang dipetakan pada Bagian 2 (tarik-lepas ke tab *Files* pada tiap entri Mendeley).
5. **Pasang dan atur Mendeley Cite di Microsoft Word.** Buka salinan kerja naskah final (mis. `naskah-lengkap-tugas-akhir-ta-unsia-mendeley.docx`, **jangan** di berkas hasil ekspor utama agar tidak tertimpa jika `scripts/ekspor_naskah_unsia.py` dijalankan lagi). Pilih **Home / Insert → Add-ins → cari `Mendeley Cite` → Add**, login dengan akun yang sama, lalu buka **Citation Settings → Change citation style → IEEE**.
6. **Sisipkan 170 klaster sitasi secara berurutan.** Ikuti daftar centang di Bagian 3 dari atas ke bawah (Bab I → Bab V → Lampiran). Karena gaya IEEE menomori rujukan berdasarkan urutan kemunculan pertama, pengerjaan berurutan akan menjaga penomoran `[1]`–`[37]` tetap sama persis dengan naskah final.
7. **Bangun Daftar Pustaka dinamis.** Hapus teks statis `[1]`–`[37]` di bawah judul **DAFTAR PUSTAKA**, letakkan kursor di sana, lalu pilih **More → Insert Bibliography** pada panel Mendeley Cite. Atur gaya paragraf menjadi *Times New Roman* 12 pt, spasi 1,5, rata gantung 1,0 cm.
8. **Simpan dan ekspor PDF.** Perbarui daftar isi/gambar/tabel (`Ctrl+A` → `F9`), pastikan tidak ada nomor sitasi ganda atau melompat, lalu ekspor ke PDF untuk unggahan sidang/repositori.

> **Catatan:** Basis data Zotero lama (`%USERPROFILE%\Zotero`) tetap dibiarkan utuh di komputer sebagai cadangan pasif jika suatu saat Anda ingin membandingkan metadata asal.

## Bagian 2. Daftar Referensi `[1]`–`[37]` dan Pemetaan 35 PDF Lokal

| No | Kata Kunci Cari di Mendeley Cite | Tipe Mendeley | Catatan Cek Metadata | Berkas PDF Lokal |
| :---: | :--- | :--- | :--- | :--- |
| `[1]` | Waluyo 2026 Perpajakan Indonesia | Book | Buku cetak komersial (tidak ada PDF); pastikan edisi `13` dan ISBN utuh. | *(tanpa PDF lokal)* |
| `[2]` | DJP 2024 Coretax PENG-32 | Web Page | Aktifkan opsi **Institution/Organization** pada penulis bila nama terpecah; cek tipe *Web Page* dan tanggal akses Nov 2026. | `03-referensi/daftar-pustaka/02 DJP 2024 PENG-32 Penyebarluasan Informasi Coretax WA Blast.pdf` |
| `[3]` | Prakoso 2026 phising taxpayer | Journal Article | Cek bulan Jul 2026, vol. 4, no. 3, hlm. 1560-1569, DOI `10.5281/zenodo.21853029`. | `03-referensi/daftar-pustaka/03 Prakoso 2026 Misuse of Taxpayer Data for Phishing Scams.pdf` |
| `[4]` | Alabdan 2020 phishing survey | Journal Article | Nama depan telah diperbaiki menjadi **`Rana Alabdan`** di `.ris`/`.bib`; nomor artikel `168` (Future Internet vol. 12 no. 10). | `03-referensi/daftar-pustaka/04 Alabdan 2020 Phishing Attacks Survey Future Internet.pdf` |
| `[5]` | DJP 2024 Himpunan pengumuman penipuan | Web Page | Aktifkan opsi **Institution/Organization**; tahun rentang `2024-2026` kadang terbaca `2024` saja di Mendeley. | `03-referensi/daftar-pustaka/05a DJP 2024 PENG-31 Waspada Penipuan.pdf`<br>`03-referensi/daftar-pustaka/05b DJP 2025 PENG-4 Waspada Penipuan.pdf`<br>`03-referensi/daftar-pustaka/05c DJP 2025 PENG-29 Waspada Penipuan.pdf`<br>`03-referensi/daftar-pustaka/05d DJP 2025 PENG-50 Waspada Penipuan.pdf`<br>`03-referensi/daftar-pustaka/05e DJP 2026 PENG-18 Waspada Penipuan.pdf` |
| `[6]` | Rahmi 2016 SMS spam filtering | Thesis | Pastikan tipe *Thesis* dengan jenis `Skripsi`, institusi `Universitas Pendidikan Indonesia`, kota `Bandung`. | `03-referensi/daftar-pustaka/06 Rahmi Wibisono 2016 Aplikasi SMS Spam Filtering UPI.pdf` |
| `[7]` | Theodorus 2021 EIConCIT SMS | Conference Proceedings | Artikel berbayar IEEE (tidak ada PDF lokal); pastikan tipe *Conference Proceedings* dan hlm. 199-203. | *(tanpa PDF lokal)* |
| `[8]` | Irawan 2021 Sisfokom klassifikasi | Journal Article | Cek nama tunggal `Hamidah` dan `Yurindra` tidak terpecah menjadi inisial; bulan Des 2021. | `03-referensi/daftar-pustaka/08 Irawan 2021 Perbandingan Klasifikasi SMS Sisfokom.pdf` |
| `[9]` | Al Ghofany 2022 TF-RF MIMSE | Conference Proceedings | Cek nama tunggal `Khairunnas` tidak terpecah; tipe *Conference Proceedings*, hlm. 117-129. | `03-referensi/daftar-pustaka/09 Al Ghofany 2022 Indonesian SMS Spam TF RF SVM.pdf` |
| `[10]` | Astuti 2024 Comparative study SMS | Journal Article | Cek bulan Feb 2024, vol. 11, no. 1, hlm. 177-186. | `03-referensi/daftar-pustaka/10 Astuti 2024 Comparative Study ML SMS SJI.pdf` |
| `[11]` | Tampinongkol 2024 INISTA phishing link | Journal Article | Judul jurnal sudah dilengkapi koma sesuai naskah; cek bulan Nov 2024. | `03-referensi/daftar-pustaka/11 Tampinongkol 2024 RF SVM Phishing Link Detection INISTA.pdf` |
| `[12]` | Al Tawil 2024 email phishing Word2Vec | Journal Article | Cek penulis kedua `Laiali Almazaydeh` dan bulan Nov 2024. | `03-referensi/daftar-pustaka/12 Al Tawil 2024 Email Phishing TFIDF Word2Vec BERT CMC.pdf` |
| `[13]` | Ningtias 2026 IKRA-ITH spam email | Journal Article | Tanpa DOI artikel (hanya URL OJS resmi); jangan biarkan Mendeley menimpa dengan DOI tingkat edisi. | `03-referensi/daftar-pustaka/13 Ningtias 2026 Komparasi SVM RF Spam Email IKRAITH.pdf` |
| `[14]` | Efendi 2025 Surabaya WhatsApp phishing | Journal Article | Cek bulan Jun 2025, vol. 11, no. 1, hlm. 101-112. | `03-referensi/daftar-pustaka/14 Efendi 2025 Deteksi Phishing WhatsApp Bahasa Surabaya MelekIT.pdf` |
| `[15]` | Saputra 2026 bot WhatsApp MISI | Journal Article | Cek nama tunggal `Husain` tidak terpecah; DOI `10.36595/misi.v9i1.1803`. | `03-referensi/daftar-pustaka/15 Saputra 2026 Implementasi SVM Bot WhatsApp Spam MISI.pdf` |
| `[16]` | Sembiring 2026 XGBoost SMOTE JSSR | Journal Article | Cek nama tunggal `Anjani`; sengaja tanpa DOI (404 Crossref), gunakan URL OJS. | `03-referensi/daftar-pustaka/16 Sembiring 2026 Optimasi XGBoost Penipuan Digital JSSR.pdf` |
| `[17]` | Mishra 2026 Linear SVC IJASCA | Journal Article | Tidak ada PDF *galley* OJS; nomor artikel `269` sudah ditambahkan (sebelumnya kosong di Zotero). | *(tanpa PDF lokal)* |
| `[18]` | Ismail 2026 SHAP IDEALIS | Journal Article | Kapitalisasi jurnal sudah dirapikan ke `IDEALIS: Indonesia Journal Information System` (bukan huruf campur). | `03-referensi/daftar-pustaka/18 Ismail 2026 Deteksi Phishing URL XGBoost XAI IDEALIS.pdf` |
| `[19]` | Suwarno 2026 browser extension Komputa | Journal Article | Cek nama tunggal `Suwarno` tidak terpecah; bulan Apr 2026. | `03-referensi/daftar-pustaka/19 Suwarno 2026 Browser Extension Phishing Komputa.pdf` |
| `[20]` | Darusalam 2024 Pedoman UNSIA | Report | Pastikan tipe *Report*, kota `Jakarta`, institusi/penerbit `Universitas Siber Asia`, dan 7 penulis lengkap. | `01-administrasi/pedoman-penulisan-ta-unsia-2024.pdf` |
| `[21]` | Sugiyono 2023 Kuantitatif Kualitatif R&D | Book | Cek nama tunggal `Sugiyono` dan edisi `2` (Alfabeta, Bandung). | `03-referensi/ebook-metodologi/Sugiyono 2023 Metode Penelitian Kuantitatif Kualitatif dan RnD.pdf` |
| `[22]` | Darwin 2021 Pendekatan Kuantitatif | Book | Cek **10 penulis** dan editor `Toman Sony Tambunan` terisi di kolom Editor. | `03-referensi/ebook-metodologi/Darwin 2021 Metode Penelitian Pendekatan Kuantitatif.pdf` |
| `[23]` | Sugiyono 2007 Statistika Penelitian | Book | Cek nama tunggal `Sugiyono`, edisi `Cet. ke-12, ed. rev.`, ISBN `978-979-8433-10-8`. | `03-referensi/ebook-metodologi/Sugiyono 2019 Statistika untuk Penelitian.pdf` |
| `[24]` | Sinambela 2014 Metodologi Kuantitatif | Book | Cek tahun `2014` dan penerbit `Graha Ilmu` Yogyakarta (bukan tahun nama berkas 2021). | `03-referensi/ebook-metodologi/Sinambela 2021 Metodologi Penelitian Kuantitatif Teoretik dan Praktik.pdf` |
| `[25]` | Peraturan Menteri 42 2016 TKT | Report | Aktifkan opsi **Institution/Organization** pada penulis; tipe *Report*, Berita Negara RI 2016 No. 1010 (salinan resmi JDIH BPK RI, 7 hlm.). | `03-referensi/daftar-pustaka/25 Permenristekdikti 2016 Nomor 42 Pengukuran dan Penetapan TKT.pdf` |
| `[26]` | Cortes Vapnik 1995 Support-vector | Journal Article | Cek bulan Sep 1995, vol. 20, no. 3, hlm. 273-297. | `03-referensi/daftar-pustaka/26 Cortes Vapnik 1995 Support Vector Networks.pdf` |
| `[27]` | Fan 2008 LIBLINEAR JMLR | Journal Article | Cek bulan Agu 2008, vol. 9, hlm. 1871-1874, URL JMLR. | `03-referensi/daftar-pustaka/27 Fan 2008 LIBLINEAR JMLR.pdf` |
| `[28]` | Pedregosa 2011 Scikit-learn JMLR | Journal Article | Cek 16 penulis lengkap, bulan Okt 2011, vol. 12, hlm. 2825-2830. | `03-referensi/daftar-pustaka/28 Pedregosa 2011 Scikit-learn JMLR.pdf` |
| `[29]` | Platt 2000 Probabilistic outputs SVM | Book Section | Pastikan tipe *Book Section*, **4 editor** (Smola, Bartlett, Schölkopf, Schuurmans), penerbit MIT Press (pracetak arsip CU Boulder, 11 hlm.). | `03-referensi/daftar-pustaka/29 Platt 2000 Probabilistic Outputs for SVMs.pdf` |
| `[30]` | Lin 2007 Platt probabilistic outputs | Journal Article | Cek bulan Okt 2007, vol. 68, no. 3, hlm. 267-276. | `03-referensi/daftar-pustaka/30 Lin 2007 Note on Platt Probabilistic Outputs SVM.pdf` |
| `[31]` | Breiman 2001 Random forests | Journal Article | Cek bulan Okt 2001, vol. 45, no. 1, hlm. 5-32. | `03-referensi/daftar-pustaka/31 Breiman 2001 Random Forests Machine Learning.pdf` |
| `[32]` | Adriani 2007 Stemming Indonesian confix | Journal Article | Artikel berbayar ACM (tidak ada PDF lokal); cek 5 penulis lengkap dan bulan Des 2007. | *(tanpa PDF lokal)* |
| `[33]` | Salton Buckley 1988 Term-weighting | Journal Article | Artikel jurnal vol. 24, no. 5, hlm. 513-523 (dilengkapi PDF laporan teknis asli Cornell TR 87-881, 23 hlm.). | `03-referensi/daftar-pustaka/33 Salton Buckley 1988 Term Weighting Approaches Cornell TR87-881.pdf` |
| `[34]` | Kohavi 1995 cross-validation IJCAI | Conference Proceedings | Tipe *Conference Proceedings*, Montreal, QC, Canada, vol. 2, hlm. 1137-1143. | `03-referensi/daftar-pustaka/34 Kohavi 1995 Cross-Validation Bootstrap IJCAI.pdf` |
| `[35]` | Sokolova Lapalme 2009 performance measures | Journal Article | Cek bulan Jul 2009, vol. 45, no. 4 (dilengkapi salinan penulis arsip RALI UdeM, 11 hlm.). | `03-referensi/daftar-pustaka/35 Sokolova Lapalme 2009 Systematic Analysis Performance Measures.pdf` |
| `[36]` | Caruana Niculescu-Mizil 2004 metric space | Conference Proceedings | Prosiding ACM KDD '04, Seattle, WA, USA, hlm. 69-78, DOI `10.1145/1014052.1014063` (metadata & abstrak terverifikasi via Semantic Scholar). | *(tanpa PDF lokal)* |
| `[37]` | Saragih 2024 Indonesian SMS GitHub | Web Page / Generic | Tipe *Web Page* / *Dataset* di Mendeley; URL GitHub MIT (data lokal berupa CSV, bukan PDF). | *(tanpa PDF lokal)* |

Total PDF lokal terverifikasi di repositori: **35 berkas**.

## Bagian 3. Peta Lengkap 170 Klaster Sitasi (Bab I–V dan Lampiran)

Kerjakan berurutan dari `#001` sampai `#170` pada salinan `.docx` final agar nomor IEEE otomatis tetap `[1]`–`[37]`.

### BAB I PENDAHULUAN › 1.1 Latar Belakang Masalah

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#001` | `[1], [2]` | Waluyo 2026; DJP 2024 | …Coretax yang dilengkapi siaran WhatsApp resmi **[1], [2]** maupun aplikasi M-Pajak [3]. Sayang… |
| [ ] | `#002` | `[3]` | Prakoso 2026 | …resmi [1], [2] maupun aplikasi M-Pajak **[3]** . Sayangnya, perluasan kanal elektroni… |
| [ ] | `#003` | `[3], [4]` | Prakoso 2026; Alabdan 2020 | …smishing) yang menyamar sebagai petugas pajak **[3], [4]** . Serangan ini menimbulkan kerugian… |
| [ ] | `#004` | `[3]` | Prakoso 2026 | …blik terhadap adopsi layanan perpajakan digital **[3]** .… |
| [ ] | `#005` | `[5]` | DJP 2024 | …berkas .apk berbahaya serta tagihan fiktif **[5]** . Sebagian pesan palsu juga… |
| [ ] | `#006` | `[2], [5]` | DJP 2024; DJP 2024 | …tax-online. Selain mencatut nama layanan resmi **[2], [5]** , penipu meniru gaya surat… |
| [ ] | `#007` | `[1]` | Waluyo 2026 | …EFIN untuk mengecoh wajib pajak awam **[1]** .… |
| [ ] | `#008` | `[6], [7], [8], [9], [10]` | Rahmi 2016; Theodorus 2021; Irawan 2021; Al Ghofany; Astuti 2024 | …memakai pembobotan frekuensi kata hingga TF-IDF **[6], [7], [8], [9], [10]** . Studi lain membandingkan Support… |
| [ ] | `#009` | `[11]` | Tampinongkol 2024 | …Forest pada fitur leksikal tautan phishing **[11]** , maupun pada teks surel… |
| [ ] | `#010` | `[12], [13]` | Al Tawil; Ningtias 2026 | …phishing serta korpus pesan singkat publik **[12], [13]** . Kajian tersebut masih terfokus… |
| [ ] | `#011` | `[14]` | Efendi 2025 | …bertumpu pada logika fuzzy berbasis aturan **[14]** atau memakai HashingVectorizer [15]… |
| [ ] | `#012` | `[15]` | Saputra 2026 | …is aturan [14] atau memakai HashingVectorizer **[15]** . Pemakaian HashingVectorizer justru… |
| [ ] | `#013` | `[15]` | Saputra 2026 | …saat sistem perlu menjelaskan alasan peringatan **[15]** . Beberapa riset teks juga… |
| [ ] | `#014` | `[6], [13]` | Rahmi 2016; Ningtias 2026 | …tautan dan ekstensi berkas ikut terbuang **[6], [13]** . Di sisi lain, studi… |
| [ ] | `#015` | `[16]` | Sembiring 2026 | …encakup berkas .apk ataupun domain perpajakan **[16]** . Padahal, riset itu membuktikan… |
| [ ] | `#016` | `[16]` | Sembiring 2026 | …mudah mengecoh penyaring kata kunci sederhana **[16]** .… |
| [ ] | `#017` | `[3]` | Prakoso 2026 | …aspek hukum tanpa detektor teks otomatis **[3]** . Untuk menjawab celah itu,… |
| [ ] | `#018` | `[17], [18]` | Mishra 2026; Ismail 2026 | …itu lalu dilengkapi penjelas kata pemicu **[17], [18]** serta verifikasi domain resmi pajak.… |
| [ ] | `#019` | `[5]` | DJP 2024 | …18] serta verifikasi domain resmi pajak.go.id **[5]** .… |
| [ ] | `#020` | `[19], [20]` | Suwarno 2026; Darusalam 2024 | …Pajak ke ekstensi peramban WhatsApp Web **[19], [20]** . Penyematan langsung di jendela… |

### BAB I PENDAHULUAN › 1.3 Batasan Masalah

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#021` | `[6]` | Rahmi 2016 | …904 SMS umum Rahmi dan Wibisono **[6]** (pascaeksklusi 239 promo) bersama 260… |
| [ ] | `#022` | `[2], [5]` | DJP 2024; DJP 2024 | …di antara 68 arsip publik 2021–2026 **[2], [5]** , dilengkapi uji lintas korpus… |

### BAB I PENDAHULUAN › 1.6 Metode Penelitian

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#023` | `[20], [21]` | Darusalam 2024; Sugiyono 2023 | …sesuai pedoman Tugas Akhir Prototype UNSIA **[20], [21]** . Pengumpulan teks memakai studi… |
| [ ] | `#024` | `[22]` | Darwin 2021 | …21]. Pengumpulan teks memakai studi dokumentasi **[22]** atas 68 arsip publik periode… |
| [ ] | `#025` | `[2], [5]` | DJP 2024; DJP 2024 | …sampai 2026, termasuk pengumuman resmi DJP **[2], [5]** . Sebanyak 65 sumber unik… |
| [ ] | `#026` | `[6]` | Rahmi 2016 | …perpajakan. Penggabungannya dengan 904 SMS umum **[6]** membentuk dataset induk 1.164 baris… |
| [ ] | `#027` | `[6]` | Rahmi 2016 | …Indonesia Repositori UPI (Rahmi & Wibisono) **[6]** 335 569 904… |
| [ ] | `#028` | `[2], [5]` | DJP 2024; DJP 2024 | …terkurasi dari 65/68 arsip publik 2021–2026 **[2], [5]** 130 130 260… |
| [ ] | `#029` | `[15]` | Saputra 2026 | …staka Sastrawi mengikuti pendekatan riset lokal **[15]** , selaras dengan penerapan stemming… |
| [ ] | `#030` | `[9]` | Al Ghofany | …penerapan stemming bahasa Indonesia pada SMS **[9]** . Tahap ini dilengkapi penyandian… |
| [ ] | `#031` | `[16]` | Sembiring 2026 | …RL guna mengembangkan teknik pelestarian tautan **[16]** sebelum ekstraksi fitur TF-IDF [10],… |
| [ ] | `#032` | `[10], [13]` | Astuti 2024; Ningtias 2026 | …tautan [16] sebelum ekstraksi fitur TF-IDF **[10], [13]** . Pembobotan tersebut dibatasi maksima… |
| [ ] | `#033` | `[17]` | Mishra 2026 | …erbaik yang mendukung keterjelasan bobot pemicu **[17]** selanjutnya ditanamkan ke purwarupa T… |
| [ ] | `#034` | `[19], [20]` | Suwarno 2026; Darusalam 2024 | …TKT Level 6 pada Gambar 1.1 **[19], [20]** .… |
| [ ] | `#035` | `[23], [24]` | Sugiyono 2007; Sinambela 2014 | …ggi bersifat jarang (sparse), hipotesis kerja **[23], [24]** memperkirakan LinearSVC menghasilka… |
| [ ] | `#036` | `[13], [17]` | Ningtias 2026; Mishra 2026 | …klasifier linear pada representasi teks pendek **[13], [17]** . Pengujiannya mencakup evaluasi 10-F… |

### BAB II LANDASAN METODE › 2.1 Penelitian Terdahulu dan Matriks Komparasi

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#037` | `[2]` | DJP 2024 | …hing untuk menyebarkan berkas .apk berbahaya **[2]** maupun tautan palsu kepada wajib… |
| [ ] | `#038` | `[1], [3], [4], [5]` | Waluyo 2026; Prakoso 2026; Alabdan 2020; DJP 2024 | …maupun tautan palsu kepada wajib pajak **[1], [3], [4], [5]** . Di Indonesia, Rahmi dan… |
| [ ] | `#039` | `[6]` | Rahmi 2016 | …[5]. Di Indonesia, Rahmi dan Wibisono **[6]** merintis korpus SMS publik untuk… |
| [ ] | `#040` | `[7]` | Theodorus 2021 | …94,12% dan 94,56%. Selanjutnya, Theodorus dkk. **[7]** menguji 4.125 SMS tiga kelas… |
| [ ] | `#041` | `[8]` | Irawan 2021 | …Pada kajian SMS lain, Irawan dkk. **[8]** mengolah 5.571 SMS Inggris dari… |
| [ ] | `#042` | `[9]` | Al Ghofany | …Bayes (96,4%). Sebaliknya, Al Ghofany dkk. **[9]** menguji 500 SMS berbahasa Indonesia… |
| [ ] | `#043` | `[10]` | Astuti 2024 | …Sebagai pembanding lintas korpus, Astuti dkk. **[10]** dan Ningtias dkk. [13] mengevaluasi… |
| [ ] | `#044` | `[13]` | Ningtias 2026 | …Astuti dkk. [10] dan Ningtias dkk. **[13]** mengevaluasi TF-IDF pada data SMS… |
| [ ] | `#045` | `[11]` | Tampinongkol 2024 | …Di ranah tautan web, Tampinongkol dkk. **[11]** mengolah 59.899 URL sah dan… |
| [ ] | `#046` | `[12]` | Al Tawil | …surel berbahasa Inggris, Al Tawil dkk. **[12]** membandingkan lima model tanpa SVM.… |
| [ ] | `#047` | `[14]` | Efendi 2025 | …penelitian pesan instan lokal, Efendi dkk. **[14]** membangun bot WhatsApp memakai lo… |
| [ ] | `#048` | `[15]` | Saputra 2026 | …WhatsApp memakai logika fuzzy. Saputra dkk. **[15]** mengaplikasikan Sastrawi pada SVM ber… |
| [ ] | `#049` | `[16]` | Sembiring 2026 | …mengorbankan keterjelasan fitur. Sembiring dkk. **[16]** menyandikan token entitas uang maupun… |
| [ ] | `#050` | `[17]` | Mishra 2026 | …dian merancang kerangka LinearSVC terjelaskan **[17]** dan memadukan komparasi model bersama… |
| [ ] | `#051` | `[18]` | Ismail 2026 | …dukan komparasi model bersama interpretasi SHAP **[18]** . Pendekatan ekstensi peramban real-t… |
| [ ] | `#052` | `[19]` | Suwarno 2026 | …telah diuji untuk mendeteksi tautan phishing **[19]** .… |
| [ ] | `#053` | `[20], [25]` | Darusalam 2024; Peraturan Menteri | …pada Permenristekdikti Nomor 42 Tahun 2016 **[20], [25]** pun menjadi acuan perancangan alat… |

### BAB II LANDASAN METODE › 2.2.1 Algoritma *Support Vector Machine*, *LinearSVC*, dan Kalibrasi Platt

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#054` | `[26]` | Cortes Vapnik | …maksimal di ruang fitur berdimensi tinggi **[26]** . Untuk matriks TF-IDF yang… |
| [ ] | `#055` | `[27], [28]` | Fan 2008; Pedregosa 2011 | …er LIBLINEAR guna meminimalkan Persamaan (2.1) **[27], [28]** . Formulasi L2-regularized L2-loss i… |
| [ ] | `#056` | `[27]` | Fan 2008 | …mengaugmentasi $b$ ke suku regularisasi L2 **[27]** , sedangkan parameter fit_intercept… |
| [ ] | `#057` | `[26]` | Cortes Vapnik | …margin pemisah antarkelas $2/\ \mathbf{w}\ _2$ **[26]** . Di samping itu, komponen… |
| [ ] | `#058` | `[29]` | Platt 2000 | …mengubah skor menjadi peluang, metode Platt **[29]** dan Lin dkk. [30] memakai… |
| [ ] | `#059` | `[30]` | Lin 2007 | …metode Platt [29] dan Lin dkk. **[30]** memakai target probabilitas teratur $… |
| [ ] | `#060` | `[28]` | Pedregosa 2011 | …t-learn 1.9.1 berbasis arsitektur pustaka inti **[28]** , partisi kalibrasi dibagi menjadi… |

### BAB II LANDASAN METODE › 2.2.2 Algoritma *Random Forest*

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#061` | `[31]` | Breiman 2001 | …acak sebagian fitur pada tiap simpul **[31]** . Pada implementasi modern scikit-lea… |
| [ ] | `#062` | `[28]` | Pedregosa 2011 | …1.9.1 yang bertumpu pada antarmuka estimator **[28]** , setiap cabang CART meminimalkan… |
| [ ] | `#063` | `[31]` | Breiman 2001 | …Berbeda dari pemungutan suara mayoritas Breiman **[31]** , predict_proba merata-ratakan pelua… |

### BAB II LANDASAN METODE › 2.2.3 Praproses Teks Bahasa Indonesia dan Pembobotan Fitur TF-IDF

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#064` | `[32]` | Adriani 2007 | …gan kata umum (stopword), stemming Sastrawi **[32]** hanya dijalankan pada token alfabetis… |
| [ ] | `#065` | `[33]` | Salton Buckley | …unigram dan bigram memakai skema TF-IDF **[33]** varian halus scikit-learn 1.9.1 [28… |
| [ ] | `#066` | `[28]` | Pedregosa 2011 | …TF-IDF [33] varian halus scikit-learn 1.9.1 **[28]** sesuai Persamaan (2.5). Komponen ment… |

### BAB II LANDASAN METODE › 2.2.4 Validasi Silang Terstratifikasi, Metrik Evaluasi, dan Kalibrasi Probabilitas

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#067` | `[34]` | Kohavi 1995 | …pada setiap partisi latih dan validasi **[34]** . Kinerja klasifikasi biner dihitung… |
| [ ] | `#068` | `[28], [35]` | Pedregosa 2011; Sokolova Lapalme | …re pada Persamaan (2.7) melalui scikit-learn **[28], [35]** . Pengukuran gabungan ini menjaga… |
| [ ] | `#069` | `[35], [36]` | Sokolova Lapalme; Caruana 2004 | …kelas diukur melalui ROC-AUC **[35]** dan PR-AUC **[36]**, sedangkan ketepatan peluang dinilai… |
| [ ] | `#070` | `[36]` | Caruana 2004 | …dan Log Loss pada Persamaan (2.8) **[36]** . Dalam perumusan tersebut, $N_{\text{… |

### BAB II LANDASAN METODE › 2.2.5 Indikator Kelayakan Purwarupa dan Kesiapterapan Teknologi (TKT Level 6)

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#071` | `[20]` | Darusalam 2024 | …awam. Mengacu pada Pedoman TA UNSIA **[20]** dan Permenristekdikti Nomor 42 Tahun… |
| [ ] | `#072` | `[25]` | Peraturan Menteri | …dan Permenristekdikti Nomor 42 Tahun 2016 **[25]** , target TKT Level 6… |
| [ ] | `#073` | `[19]` | Suwarno 2026 | …menargetkan latensi di bawah 100 ms **[19]** . Hasil klasifikasi dipetakan ke… |
| [ ] | `#074` | `[2], [5]` | DJP 2024; DJP 2024 | …pada domain pajak.go.id beserta subdomainnya **[2], [5]** , sedangkan tautan singkat t.kemenkeu… |
| [ ] | `#075` | `[17], [18]` | Mishra 2026; Ismail 2026 | …itu, bobot fitur linear dan SHAP **[17], [18]** diterjemahkan ke indikator pemicu awa… |

### BAB II LANDASAN METODE › 2.3 Prosedur Operasional dan Bagan Alir Penelitian

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#076` | `[20], [21]` | Darusalam 2024; Sugiyono 2023 | …kurasi teks hingga uji antarmuka pengguna **[20], [21]** . Seluruh pelatihan mengunci pengacak… |
| [ ] | `#077` | `[28]` | Pedregosa 2011 | …agar eksperimen dapat diulang secara konsisten **[28]** . Sistem memproses vektor TF-IDF… |
| [ ] | `#078` | `[2], [5], [6], [7], [37]` | DJP 2024; DJP 2024; Rahmi 2016; Theodorus 2021; Saragih 2024 | …dan korpus perluasan 2.521 baris ber-SHA-256 **[2], [5], [6], [7], [37]** .… |
| [ ] | `#079` | `[28], [32]` | Pedregosa 2011; Adriani 2007 | …dan mempertahankan token minimal dua huruf **[28], [32]** .… |
| [ ] | `#080` | `[28], [34]` | Pedregosa 2011; Kohavi 1995 | …korpus perluasan menyisakan 2.519 baris unik **[28], [34]** .… |
| [ ] | `#081` | `[27], [28], [29], [30], [33], [34]` | Fan 2008; Pedregosa 2011; Platt 2000; Lin 2007; Salton Buckley; Kohavi 1995 | …ikalibrasi memakai Platt scaling lima lipatan **[27], [28], [29], [30], [33], [34]** .… |
| [ ] | `#082` | `[17], [18], [35]` | Mishra 2026; Ismail 2026; Sokolova Lapalme | …serta pemeringkatan bobot linear dan SHAP **[17], [18], [35]** .… |
| [ ] | `#083` | `[19], [25]` | Suwarno 2026; Peraturan Menteri | …awam guna memenuhi TKT Level 6 **[19], [25]** .… |

### BAB II LANDASAN METODE › 2.4 Waktu dan Lokasi Penelitian

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#084` | `[2], [5]` | DJP 2024; DJP 2024 | …oduksi maupun data internal otoritas perpajakan **[2], [5]** . Rincian jadwal tercantum di… |

### BAB II LANDASAN METODE › 2.5 Alat dan Bahan Penelitian

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#085` | `[28]` | Pedregosa 2011 | …emakai Python 3.14.7 bersama Scikit-learn 1.9.1 **[28]** dan Sastrawi 1.0.1 [32]. Pustaka… |
| [ ] | `#086` | `[32]` | Adriani 2007 | …Scikit-learn 1.9.1 [28] dan Sastrawi 1.0.1 **[32]** . Pustaka pendukung meliputi Pandas… |

### BAB II LANDASAN METODE › 2.6 Cara Pengumpulan dan Analisis Data

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#087` | `[22]` | Darwin 2021 | …n bahan perpajakan menerapkan studi dokumentasi **[22]** atas 68 arsip publik periode… |
| [ ] | `#088` | `[2], [5], [6]` | DJP 2024; DJP 2024; Rahmi 2016 | …normal) dalam korpus induk 1.164 baris **[2], [5], [6]** .… |
| [ ] | `#089` | `[34]` | Kohavi 1995 | …Dalam pelaksanaan 10-Fold CV **[34]** , vektorizer TF-IDF selalu dibangun… |
| [ ] | `#090` | `[28]` | Pedregosa 2011 | …di tiap lipatan latih melalui scikit-learn **[28]** untuk mencegah kebocoran data validas… |
| [ ] | `#091` | `[7]` | Theodorus 2021 | …atas 1.360 pesan unik Theodorus dkk. **[7]** dan Saragih [37] guna mengukur… |
| [ ] | `#092` | `[37]` | Saragih 2024 | …unik Theodorus dkk. [7] dan Saragih **[37]** guna mengukur generalisasi eksternal.… |

### BAB II LANDASAN METODE › 2.7 Definisi Operasional Variabel dan Parameter

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#093` | `[22], [23], [24]` | Darwin 2021; Sugiyono 2007; Sinambela 2014 | …pengukuran sesuai kaidah pengujian kuantitatif **[22], [23], [24]** . Variabel bebas berskala vektor… |
| [ ] | `#094` | `[27], [28], [30], [31]` | Fan 2008; Pedregosa 2011; Lin 2007; Breiman 2001 | …pohon Random Forest, dan kalibrasi Platt **[27], [28], [30], [31]** . Sementara itu, ukuran kinerja… |
| [ ] | `#095` | `[25], [35], [36]` | Peraturan Menteri; Sokolova Lapalme; Caruana 2004 | …beserta indikator kelayakan TKT Level 6 **[25], [35], [36]** tersusun lengkap pada Lampiran (Tabel… |

### BAB III IMPLEMENTASI METODE USULAN › 3.1 Arsitektur Implementasi Metode Usulan

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#096` | `[28]` | Pedregosa 2011 | …dalam sistem perangkat lunak Python 3.14.7 **[28]** . Arsitektur sistem memisahkan alur… |
| [ ] | `#097` | `[27], [28], [31], [33]` | Fan 2008; Pedregosa 2011; Breiman 2001; Salton Buckley | …as ke app/backend/model_phishing_pajak.joblib **[27], [28], [31], [33]** . Selanjutnya, alur daring memuat… |
| [ ] | `#098` | `[19]` | Suwarno 2026 | …melayani aplikasi web dan ekstensi peramban **[19]** , sebagaimana ditunjukkan pada Gambar… |

### BAB III IMPLEMENTASI METODE USULAN › 3.2 Implementasi Kurasi Korpus dan Praproses Teks

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#099` | `[2], [5]` | DJP 2024; DJP 2024 | …ml/korpus_pajak.py dan ml/kurasi_dataset.py **[2], [5]** . Skrip strip_djp_boilerplate menang… |
| [ ] | `#100` | `[6]` | Rahmi 2016 | …904 SMS umum Rahmi dan Wibisono **[6]** (sesudah menyisihkan 239 iklan promo)… |
| [ ] | `#101` | `[7]` | Theodorus 2021 | …dengan 2.743 SMS biner Theodorus dkk. **[7]** dan 348 SMS biner Saragih… |
| [ ] | `#102` | `[37]` | Saragih 2024 | …[7] dan 348 SMS biner Saragih **[37]** . Fungsi clean_text kurasi empat… |
| [ ] | `#103` | `[32]` | Adriani 2007 | …roses teks pelatihan maupun permintaan pengguna **[32]** . Setiap pesan masukan melewati… |
| [ ] | `#104` | `[32]` | Adriani 2007 | …bentuk kata dasar lewat Sastrawi 1.0.1 **[32]** .… |

### BAB III IMPLEMENTASI METODE USULAN › 3.3 Implementasi Pelatihan Model, Penyetelan Hiperparameter, dan Kalibrasi

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#105` | `[28]` | Pedregosa 2011 | …penaksiran model agar eksperimen dapat diulang **[28]** . Pada korpus induk 1.164… |
| [ ] | `#106` | `[34]` | Kohavi 1995 | …di tiap lipatan Stratified 10-Fold CV **[34]** untuk pembobotan TF-IDF [28], [33]… |
| [ ] | `#107` | `[28], [33]` | Pedregosa 2011; Salton Buckley | …10-Fold CV [34] untuk pembobotan TF-IDF **[28], [33]** tanpa kebocoran kosakata.… |
| [ ] | `#108` | `[27], [29], [30]` | Fan 2008; Platt 2000; Lin 2007 | …mi tingkat keyakinan peringatan secara intuitif **[27], [29], [30]** . Oleh karena itu, _make_calibrated_s… |
| [ ] | `#109` | `[28]` | Pedregosa 2011 | …hirnya tanpa membocorkan informasi antarlipatan **[28]** .… |
| [ ] | `#110` | `[7], [37]` | Theodorus 2021; Saragih 2024 | …perluas 2.519 baris pasca-Sastrawi (Stage 4C) **[7], [37]** , sebelum mengekspor .joblib dan… |
| [ ] | `#111` | `[17], [18]` | Mishra 2026; Ismail 2026 | …nilai SHAP pada 232 data uji **[17], [18]** .… |

### BAB III IMPLEMENTASI METODE USULAN › 3.4 Implementasi Purwarupa Sistem Terpadu Tingkat Kesiapan Teknologi 6

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#112` | `[25]` | Peraturan Menteri | …memenuhi kriteria purwarupa TKT Level 6 **[25]** , alur layanan daring dibuat… |
| [ ] | `#113` | `[17]` | Mishra 2026 | …menyusun alasan awam beserta sorotan teks **[17]** .… |
| [ ] | `#114` | `[19]` | Suwarno 2026 | …app/extension/) memantau obrolan secara lokal **[19]** . Skrip content.js mengamati DOM… |

### BAB IV HASIL DAN ANALISA › 4.1 Hasil Eksperimen Komparasi Klasifikasi dan Penyetelan Hiperparameter

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#115` | `[13], [31]` | Ningtias 2026; Breiman 2001 | …F1 95,03% (TN=137, FP=3, FN=6, TP=86) **[13], [31]** .… |
| [ ] | `#116` | `[34]` | Kohavi 1995 | …Cross-Validation terisolasi TF-IDF (n = 927) **[34]** , LinearSVC bawaan mencatat F1-Scor… |
| [ ] | `#117` | `[28]` | Pedregosa 2011 | …lebih lambat). Pencarian grid 36 kandidat **[28]** mengunggulkan LinearSVC (C=2.0,… |
| [ ] | `#118` | `[27]` | Fan 2008 | …97,16% (± 2,41%) dalam 0,0044 detik **[27]** . Sebaliknya, Random Forest optimal… |
| [ ] | `#119` | `[31]` | Breiman 2001 | …94,07% (± 2,92%) dan 0,4857 detik **[31]** .… |
| [ ] | `#120` | `[29], [30]` | Platt 2000; Lin 2007 | …selisih tidak bermakna (p = 0,7266) **[29], [30]** . Dampak keunggulan latih 110,89… |
| [ ] | `#121` | `[35], [36]` | Sokolova Lapalme; Caruana 2004 | …0,9936 **[35]** dan PR-AUC 0,9943 terhadap 0,9909 **[36]**. Pergeseran satu sampel LinearSVC… |

### BAB IV HASIL DAN ANALISA › 4.2 Analisis Kalibrasi Probabilitas dan Studi Ablatif Fitur

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#122` | `[29], [30]` | Platt 2000; Lin 2007 | …menjawab Rumusan Masalah 2 dan 3 **[29], [30]** . Pada holdout n =… |
| [ ] | `#123` | `[32], [33]` | Adriani 2007; Salton Buckley | …skenario ablatif dijalankan pada Tabel L.8 **[32], [33]** . Setelan utama (teks_sastrawi, big… |
| [ ] | `#124` | `[16]` | Sembiring 2026 | …angka menurunkannya ke 95,81% (RF 92,42%) **[16]** , unigram saja ke 95,94%,… |
| [ ] | `#125` | `[9], [32]` | Al Ghofany; Adriani 2007 | …0,0006 poin (RF 94,55% tanpa Sastrawi) **[9], [32]** . Penyandian token dan bigram… |

### BAB IV HASIL DAN ANALISA › 4.3 Analisis Ketahanan Bias Kata Kunci Pajak dan Generalisasi Lintas Korpus

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#126` | `[2], [5]` | DJP 2024; DJP 2024 | …(FP=1, FN=1; 20/21 pesan aman lolos) **[2], [5]** . Pada 10-Fold CV 260… |
| [ ] | `#127` | `[7]` | Theodorus 2021 | …Tahap 4B (1.360 pesan Theodorus dkk. **[7]** dan Saragih [37]), LinearSVC menjag… |
| [ ] | `#128` | `[37]` | Saragih 2024 | …pesan Theodorus dkk. [7] dan Saragih **[37]** ), LinearSVC menjaga Recall 80,28%… |

### BAB IV HASIL DAN ANALISA › 4.4 Analisis Interpretabilitas Fitur dan Kesalahan Prediksi

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#129` | `[17], [18]` | Mishra 2026; Ismail 2026 | …awam Rumusan Masalah 1 dan 3 **[17], [18]** . Token pemicu terkuat meliputi… |
| [ ] | `#130` | `[6]` | Rahmi 2016 | …ementara nama1 (-1,2720) dan 2016 (-0,6664) **[6]** disaring.… |

### BAB IV HASIL DAN ANALISA › 4.5 Hasil Pengujian Purwarupa Web, Ekstensi WhatsApp Web, dan Kondisi Nyata

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#131` | `[25]` | Peraturan Menteri | …tautan. Sintesis kondisi nyata TKT 7 **[25]** dan sepuluh studi [6], [7],… |
| [ ] | `#132` | `[6], [7], [9], [10], [11], [13], [15], [16], [17], [19]` | Rahmi 2016; Theodorus 2021; Al Ghofany; Astuti 2024; Tampinongkol 2024; Ningtias 2026; Saputra 2026; Sembiring 2026; Mishra 2026; Suwarno 2026 | …TKT 7 [25] dan sepuluh studi **[6], [7], [9], [10], [11], [13], [15], [16], [17], [19]** tersaji di Tabel 4.2 serta… |

### LAMPIRAN › Lampiran 1. Matriks Penelitian Terdahulu

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#133` | `[3]` | Prakoso 2026 | …Prakoso dkk. (2026) **[3]** Kajian yuridis penipuan Coretax,… |
| [ ] | `#134` | `[6]` | Rahmi 2016 | …Rahmi (2016) **[6]** 1.140 SMS Indonesia (Term Frequenc… |
| [ ] | `#135` | `[7]` | Theodorus 2021 | …Theodorus dkk. (2021) **[7]** 4.125 SMS Indonesia 3 kelas… |
| [ ] | `#136` | `[8]` | Irawan 2021 | …Irawan dkk. (2021) **[8]** 5.571 SMS Inggris UCI (4.824… |
| [ ] | `#137` | `[9]` | Al Ghofany | …Al Ghofany dkk. (2022) **[9]** 500 SMS Indonesia (Nazief-Adriani,… |
| [ ] | `#138` | `[10]` | Astuti 2024 | …Astuti dkk. (2024) **[10]** 5.574 SMS Inggris UCI memakai… |
| [ ] | `#139` | `[11]` | Tampinongkol 2024 | …Tampinongkol dkk. (2024) **[11]** 59.899 URL (9 fitur leksikal… |
| [ ] | `#140` | `[12]` | Al Tawil | …Al Tawil dkk. (2024) **[12]** 18.650 surel Inggris (TF-IDF, Word… |
| [ ] | `#141` | `[13]` | Ningtias 2026 | …Ningtias dkk. (2026) **[13]** 5.572 SMS Inggris (TF-IDF +… |
| [ ] | `#142` | `[14]` | Efendi 2025 | …Efendi dkk. (2025) **[14]** Bot WhatsApp dialek Indonesia &… |
| [ ] | `#143` | `[15]` | Saputra 2026 | …Saputra dkk. (2026) **[15]** 1.320 pesan WA & SMS… |
| [ ] | `#144` | `[16]` | Sembiring 2026 | …Sembiring dkk. (2026) **[16]** 2.320 pesan Indonesia (token entita… |
| [ ] | `#145` | `[17]` | Mishra 2026 | …Mishra & Yadav (2026) **[17]** 5.572 SMS Inggris (TF-IDF +… |
| [ ] | `#146` | `[18]` | Ismail 2026 | …Ismail dkk. (2026) **[18]** 11.430 URL (87 fitur leksikal,… |
| [ ] | `#147` | `[19]` | Suwarno 2026 | …Suwarno dkk. (2026) **[19]** 235.370 URL (13 fitur URL… |

### LAMPIRAN › Lampiran 2. Jadwal, Alat, Bahan, dan Definisi Operasional

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#148` | `[28], [32]` | Pedregosa 2011; Adriani 2007 | …1.9.1 (LinearSVC, RF, Platt), Sastrawi 1.0.1 **[28], [32]** … |
| [ ] | `#149` | `[19], [25]` | Suwarno 2026; Peraturan Menteri | …Cek Pesan Pajak, ekstensi Manifest V3 **[19], [25]** … |
| [ ] | `#150` | `[6]` | Rahmi 2016 | …phishing, 569 aman); 239 promo disisihkan **[6]** … |
| [ ] | `#151` | `[2], [5]` | DJP 2024; DJP 2024 | …phishing, 110 resmi DJP, 20 normal) **[2], [5]** … |
| [ ] | `#152` | `[2], [5], [6]` | DJP 2024; DJP 2024; Rahmi 2016 | ….159 unik pasca-Sastrawi) terverifikasi SHA-256 **[2], [5], [6]** … |
| [ ] | `#153` | `[7], [37]` | Theodorus 2021; Saragih 2024 | …(2.519 unik), termasuk 1.360 pesan eksternal **[7], [37]** … |
| [ ] | `#154` | `[28], [32]` | Pedregosa 2011; Adriani 2007 | …stopword, dan Sastrawi (len > 2) **[28], [32]** … |
| [ ] | `#155` | `[28], [33]` | Pedregosa 2011; Salton Buckley | …3.000 fitur (ablatif 1.500 & 5.000) **[28], [33]** … |
| [ ] | `#156` | `[27], [28]` | Fan 2008; Pedregosa 2011 | …class_weight {None, balanced}, max_iter=5000 **[27], [28]** … |
| [ ] | `#157` | `[28], [31]` | Pedregosa 2011; Breiman 2001 | …30}, min_samples_split {2, 5}, class_weight **[28], [31]** … |
| [ ] | `#158` | `[28], [29], [30]` | Pedregosa 2011; Platt 2000; Lin 2007 | …sigmoid", cv=5) merata-ratakan lima submodel **[28], [29], [30]** … |
| [ ] | `#159` | `[35], [36]` | Sokolova Lapalme; Caruana 2004 | …ROC-AUC **[35]**; PR-AUC, Brier Score, Log Loss ($\epsilon = 10^{-15}$) **[36]** … |
| [ ] | `#160` | `[19], [25]` | Suwarno 2026; Peraturan Menteri | …/ $p \ge 0,75$), SEDANG, RENDAH **[19], [25]** … |

### LAMPIRAN › Lampiran 4. Evaluasi ROC-PR, Studi Ablatif, Bobot Fitur, Analisis Kesalahan, dan Hasil Uji Purwarupa

| Cek | Kode | Sitasi | Petunjuk Cari | Konteks Kalimat |
| :---: | :---: | :---: | :--- | :--- |
| [ ] | `#161` | `[6]` | Rahmi 2016 | …Rahmi (2016) **[6]** ; Theodorus dkk. (2021) [7]… |
| [ ] | `#162` | `[7]` | Theodorus 2021 | …Rahmi (2016) [6]; Theodorus dkk. (2021) **[7]** 1.140 SMS (TF) & 4.125… |
| [ ] | `#163` | `[9]` | Al Ghofany | …Al Ghofany dkk. (2022) **[9]** ; Astuti dkk. (2024) [10]… |
| [ ] | `#164` | `[10]` | Astuti 2024 | …dkk. (2022) [9]; Astuti dkk. (2024) **[10]** 500 SMS Indo & 5.574… |
| [ ] | `#165` | `[11]` | Tampinongkol 2024 | …Tampinongkol dkk. (2024) **[11]** ; Ningtias dkk. (2026) [13]… |
| [ ] | `#166` | `[13]` | Ningtias 2026 | …dkk. (2024) [11]; Ningtias dkk. (2026) **[13]** 59.899 URL & 5.572 SMS… |
| [ ] | `#167` | `[15]` | Saputra 2026 | …Saputra dkk. (2026) **[15]** ; Sembiring dkk. (2026) [16]… |
| [ ] | `#168` | `[16]` | Sembiring 2026 | …dkk. (2026) [15]; Sembiring dkk. (2026) **[16]** 1.320 WA/SMS (Hashing) & 2.320… |
| [ ] | `#169` | `[17]` | Mishra 2026 | …Mishra & Yadav (2026) **[17]** ; Suwarno dkk. (2026) [19]… |
| [ ] | `#170` | `[19]` | Suwarno 2026 | …Yadav (2026) [17]; Suwarno dkk. (2026) **[19]** 5.572 SMS (TF-IDF) & 235.370… |
