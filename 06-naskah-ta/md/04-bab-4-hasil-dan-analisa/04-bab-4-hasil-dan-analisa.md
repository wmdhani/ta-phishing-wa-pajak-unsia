# BAB IV HASIL DAN ANALISA

## 4.1 Hasil Eksperimen Komparasi Klasifikasi dan Penyetelan Hiperparameter

Pengujian ini menjawab kebutuhan tolok ukur komparatif pada Rumusan Masalah 2 melalui Tujuan 2. Eksperimen dijalankan lewat `ml/eksperimen_komparasi.py` (`random_state=42`, 305,86 detik) pada 1.159 teks unik hasil deduplikasi dari 1.164 baris induk (927 latih, 232 uji). Pada *baseline* *holdout* (`n = 232`), `LinearSVC` bawaan meraih *Accuracy* 96,12% dan *F1-Score* 94,97% (`TN=138`, `FP=2`, `FN=7`, `TP=85`), sejajar dengan *Random Forest* (`n_estimators=200`) pada akurasi 96,12% dan *F1* 95,03% (`TN=137`, `FP=3`, `FN=6`, `TP=86`) [13], [31].

Pada *Stratified 10-Fold Cross-Validation* terisolasi TF-IDF (`n = 927`) [34], `LinearSVC` bawaan mencatat *F1-Score* 97,04% (± 2,71%) dan akurasi 97,63% (± 2,20%) dalam 0,0032 detik per lipatan. *Random Forest* meraih 93,68% (± 3,20%) dan akurasi 94,93% dalam 0,7508 detik (238,23 kali lebih lambat). Pencarian *grid* 36 kandidat [28] mengunggulkan `LinearSVC` (`C=2.0`, `class_weight=None`) pada *F1* 97,16% (± 2,41%) dalam 0,0044 detik [27]. Sebaliknya, *Random Forest* optimal (`n_estimators=100`, `max_depth=None`, `min_samples_split=2`, `class_weight=None`) bertahan di 94,07% (± 2,92%) dan 0,4857 detik [31].

Pada *holdout* (`n = 232`), kalibrasi *Platt scaling* menggeser akurasi `LinearSVC` ke 95,69% (95% CI 93,10% hingga 98,28%; `FP=3`, `FN=7`) versus *Random Forest* 96,55% (`FP=2`, `FN=6`). Uji McNemar menunjukkan selisih tidak bermakna (p = 0,7266) [29], [30]. Dampak keunggulan latih 110,89 kali lebih cepat itu langsung terasa di lapangan karena model sigap diperbarui saat skrip *Coretax* berubah. Di sisi risiko, `FN=7` berpotensi meloloskan berkas `.apk`, sedangkan `FP=3` menghambat siaran sah DJP.

Tabel 4.1 Hasil Komparasi Kinerja Klasifikasi pada Berbagai Tahap Evaluasi

| Tahap Evaluasi | Model | Akurasi (%) | Presisi (%) | *Recall* (%) | F1 (%) | ROC-AUC |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| *Baseline Holdout* (n = 232) | `LinearSVC` | 96,12 | 97,70 | 92,39 | 94,97 | 0,9955 |
| | *Random Forest* | 96,12 | 96,63 | 93,48 | 95,03 | 0,9939 |
| 10-*Fold* CV *Default* (n = 927) | `LinearSVC` | 97,63 | 97,37 | 96,76 | 97,04 | 0,9956 |
| | *Random Forest* | 94,93 | 93,69 | 93,78 | 93,68 | 0,9905 |
| 10-*Fold* CV *Tuned* (n = 927) | `LinearSVC` (`C=2.0`) | **97,74** | **97,61** | **96,76** | **97,16** | **0,9956** |
| | *Random Forest* | 95,25 | 94,46 | 93,78 | 94,07 | 0,9901 |
| *Holdout* Final (n = 232) | `LinearSVC` Platt | 95,69 | 96,59 | 92,39 | 94,44 | **0,9957** |
| | *Random Forest* | **96,55** | **97,73** | **93,48** | **95,56** | 0,9936 |
| Kontrol Tanpa Pajak (n = 45) | `LinearSVC` Platt | 42,22 | 45,00 | 37,50 | 40,91 | 0,3571 |
| | *Random Forest* | 33,33 | 31,25 | 20,83 | 25,00 | 0,3502 |
| *Subset* Pajak Seimbang (n = 45) | `LinearSVC` Platt | 95,56 | 95,83 | 95,83 | 95,83 | **0,9960** |
| | *Random Forest* | 95,56 | 95,83 | 95,83 | 95,83 | 0,9752 |
| 10-*Fold* CV Pajak (n = 260) | `LinearSVC` (`C=2.0`) | **98,08** | **96,52** | **100,00** | **98,17** | **0,9947** |
| | *Random Forest* | 93,46 | 92,99 | 94,62 | 93,57 | 0,9905 |
| *Zero-Shot* Eksternal (n = 1.360) | `LinearSVC` Platt | **64,19** | **40,99** | **80,28** | **54,27** | **0,7875** |
| | *Random Forest* | 62,35 | 36,99 | 60,00 | 45,76 | 0,6978 |
| *Holdout* Diperluas (n = 504) | `LinearSVC` Platt | **96,03** | **96,75** | **90,85** | **93,71** | **0,9883** |
| | *Random Forest* | 92,46 | 92,00 | 84,15 | 87,90 | 0,9771 |
| 10-*Fold* CV Diperluas (n = 2.519) | `LinearSVC` (`C=2.0`) | **94,72** | 92,96 | **90,76** | **91,81** | **0,9832** |
| | *Random Forest* | 94,32 | **93,09** | 89,30 | 91,11 | 0,9799 |

Sumber: Pengolahan hasil eksperimen `05-hasil-evaluasi/csv/tabel_komparasi_utama.csv` (2026).

Sebaran *Confusion Matrix* pada `n = 232` tersaji di Gambar 4.1, sedangkan Gambar L.2 mencatat *ROC-AUC* 0,9957 terhadap 0,9936 dan *PR-AUC* 0,9943 terhadap 0,9909 [35]. Pergeseran satu sampel `LinearSVC` Platt muncul pada `idx=1082` (`p=0,5506`) akibat perataan lima submodel `CalibratedClassifierCV` (sebelum kalibrasi `LinearSVC` `C=2.0` meraih akurasi 96,12%). Selisih satu pesan resmi itu menegaskan pentingnya kalibrasi peluang serta daftar putih domain.

![Perbandingan Confusion Matrix Uji Holdout](../../aset-gambar/Gambar 4.1 Perbandingan Confusion Matrix Uji Holdout.png)

Gambar 4.1 Perbandingan *Confusion Matrix* Uji *Holdout*.

## 4.2 Analisis Kalibrasi Probabilitas dan Studi Ablatif Fitur

Penyajian tingkat risiko di antarmuka menuntut peluang yang selaras dengan kejadian nyata guna menjawab Rumusan Masalah 2 dan 3 [29], [30]. Pada *holdout* `n = 232`, `LinearSVC` Platt mencatat *Brier Score* 0,02542 dan *Log Loss* 0,09186, yakni 39,68% dan 42,12% lebih rendah daripada *Random Forest* (*Brier* 0,04214; *Log Loss* 0,15870). Pada Gambar 4.2, hanya 22 pesan (9,48%) `LinearSVC` berada di zona ragu 0,2 hingga 0,8, berbanding 59 pesan (25,43%) pada *Random Forest* yang berisiko memicu *alert fatigue* bagi wajib pajak.

![Evaluasi Kalibrasi Probabilitas Model](../../aset-gambar/Gambar 4.2 Evaluasi Kalibrasi Probabilitas Model.png)

Gambar 4.2 Evaluasi Kalibrasi Probabilitas Model.

Untuk memvalidasi praproses Tujuan 1 dalam menjawab Rumusan Masalah 1, enam skenario ablatif dijalankan pada Tabel L.8 [32], [33]. Setelan utama (`teks_sastrawi`, *bigram* `(1, 2)`, 3.000 fitur) meraih *F1* CV `LinearSVC` tertinggi 97,16%. Peniadaan `token_apk`, `token_url`, dan angka menurunkannya ke 95,81% (RF 92,42%) [16], *unigram* saja ke 95,94%, dan Sastrawi berselisih 0,0006 poin (RF 94,55% tanpa Sastrawi) [9], [32]. Penyandian token dan *bigram* memisahkan `.apk` serta tautan tiruan dari gaya surat dinas, sedangkan lonjakan *holdout* `1_Tanpa_Token_Entitas` (97,84%) karena peleburan `pajak.go.id` ke `token_url` mewajibkan daftar putih domain.

## 4.3 Analisis Ketahanan Bias Kata Kunci Pajak dan Generalisasi Lintas Korpus

Pengujian Tahap 4A menjawab Rumusan Masalah 2 mengenai *keyword bias* pada 45 pesan pajak *holdout* (21 aman: 19 siaran DJP dan 2 normal; serta 24 *phishing*). Ketika `LinearSVC` Platt hanya dilatih 712 SMS umum, akurasinya anjlok ke 42,22% (*F1* 40,91%; *ROC-AUC* 0,3571). Sebanyak 11 pesan aman terblokir (`FP=11`; spesifisitas 47,62%) dan 15 penipuan lolos (`FN=15`), sementara *Random Forest* merosot ke 33,33% (`FP=11`, `FN=19`). Hasil itu menunjukkan bagaimana penyaring konvensional salah memblokir istilah *pajak* dan *npwp* di lapangan.

Masuknya korpus seimbang mengangkat kedua model ke akurasi 95,56% dan *F1* 95,83% (`FP=1`, `FN=1`; 20/21 pesan aman lolos) [2], [5]. Pada 10-*Fold* CV 260 baris pajak, `LinearSVC` meraih *F1* 98,17% (*Recall* 100,00%) di atas *Random Forest* (93,57%). Pada *zero-shot* Tahap 4B (1.360 pesan Theodorus dkk. [7] dan Saragih [36]), `LinearSVC` menjaga *Recall* 80,28% (*F1* 54,27%) versus 60,00% (45,76%), meski presisi 40,99% (`FP=416`) akibat pergeseran gaya 2016 ke 2021–2024 dan rasio 90:4.

Setelah korpus diperluas ke 2.519 baris pada Tahap 4C (Gambar L.4), akurasi *holdout* (`n = 504`) `LinearSVC` pulih ke 96,03% berbanding 92,46% pada *Random Forest*, sedangkan 10-*Fold* CV mencatat 91,81% melawan 91,11%. Pemulihan tersebut membuktikan kurasi korpus berkala mampu menjaga daya tangkal model lintas periode.

## 4.4 Analisis Interpretabilitas Fitur dan Kesalahan Prediksi

Transparansi model dikaji lewat koefisien `LinearSVC` (Gambar L.3, Tabel L.9) dan SHAP di Gambar L.5 guna menopang alasan awam Rumusan Masalah 1 dan 3 [17], [18]. Token pemicu terkuat meliputi `no` (+2,2405), `sms` (+1,6940), `rekening` (+1,5083), `info` (+1,4054), `segera` (+1,3778), `pin` (+1,3729), `token_apk` (+1,3582), dan `token_url` (+1,3550). Penahan negatif mencakup `resmi` (-1,0706; *mean* `|SHAP|` 0,0341), `laman`, `kp2kp`, serta `pratama`, sementara `nama1` (-1,2720) dan `2016` (-0,6664) [6] disaring.

Penelusuran 13 galat pada Tabel L.10 (`LinearSVC` 10, *Random Forest* 8, irisan 5) memperlihatkan dampak arsitektur hibrida terhadap kasus nyata. Pada pemutakhiran NIK `idx=1003` (`form-wajibpajak-djp.com`), `LinearSVC` memberi `p=0,787`, sedangkan *Random Forest* meloloskannya (`p=0,340`). Sebaliknya, pada surat halus `idx=960` (`MPajak_Aktivasi_KSWP.apk`), `LinearSVC` tertahan (`p=0,424`), lalu aturan `has_apk` di `app/backend/inference.py` menaikkannya ke `TINGGI`.

Pada imbauan resmi `idx=1082` (`www.pajak.go.id`), kedua model murni terseret `token_url` dan `login` (`p=0,551` vs `0,600`). Pada evaluasi *out-of-sample*, `is_official_djp_domain` melindunginya di status `WASPADA` (bukan `BAHAYA`), sedangkan pengujian bundel 1.159 baris tidak diklaim karena *in-sample*. Dua penipuan transfer akrab (`idx=314` `p=0,033`; `idx=102` `p=0,392`) luput akibat bobot `mandiri` (-0,7612).

## 4.5 Hasil Pengujian Purwarupa Web, Ekstensi WhatsApp Web, dan Kondisi Nyata

Pengujian Pytest 9.2.0 dan `ml/benchmark_purwarupa.py` meluluskan 29 fungsi uji (`UJI-01` hingga `UJI-16`) dalam 7,88 detik pada Tabel L.11. Muat bundel `.joblib` memakan 129,578 ms, rerata `predict_message` (`n = 232`) 14,542 ms (*P95* 16,971 ms), `POST /predict` `TestClient` 35,651 ms (*P95* 52,524 ms; maks. 62,120 ms), serta *batch* 50 pesan 50,295 ms sehingga verifikasi berjalan instan.

Antarmuka web *Cek Pesan Pajak* pada Gambar 4.3 menjawab Rumusan Masalah 1 dan 3. Web memuat tiga tab (**Cek Pesan**, **Web Resmi & Ciri Scam**, **Darurat .apk**), kartu vonis, sorotan `.apk`/tautan, **Alasan Deteksi**, serta **Langkah Aman** tanpa basis data. Pada uji, `Pembaruan_Coretax_DJP.apk` memicu `BAHAYA / SCAM` (`Scam 92%`), sedangkan `djponline.pajak.go.id` (`0,1023`) dan `17.00` aman.

![Antarmuka Web Cek Pesan Pajak dan Respons API](../../aset-gambar/Gambar 4.3 Tangkapan Layar Antarmuka Web Cek Pesan Pajak dan Respons API.png)

Gambar 4.3 Tangkapan Layar Antarmuka Web *Cek Pesan Pajak* dan Respons API.

Untuk menuntaskan hambatan salin-tempel pada Rumusan Masalah 3, ekstensi *Chrome Manifest V3* menyematkan tombol **Cek Pesan Pajak** dan lencana risiko langsung di *WhatsApp Web*. Pengujian `/simulasi-wa` dan `popup.html` (Gambar L.6) menandai `Pembaruan_Coretax_DJP.apk` (`Scam 84%`) sebelum warga mengeklik tautan. Sintesis kondisi nyata TKT 7 [25] dan sepuluh studi [6], [7], [9], [10], [11], [13], [15], [16], [17], [19] tersaji di Tabel 4.2 serta L.12.

Tabel 4.2 Perbandingan Hasil Pengujian Penelitian terhadap Kondisi Nyata Operasional

| Aspek Perbandingan | Hasil Pengujian Penelitian | Kondisi Nyata & Implikasi |
| :--- | :--- | :--- |
| Model & Kalibrasi | `LinearSVC` CV 97,16%, 110,89× cepat, *Brier* 0,02542, ragu 9,48%. | Zona ragu memicu *alert fatigue*; latih cepat bantu pembaruan *Coretax*. |
| Korpus & *Domain Shift* | Kontrol 42,22%, seimbang 95,56%; diperluas pulih ke 96,03%. | Penyaring umum blokir siaran DJP; butuh kurasi aduan berkala. |
| Kasus Nyata & Hibrida | SVM tangkap `0,787`, `.apk` ditangkal aturan, `pajak.go.id` dijaga. | Surat halus, transfer akrab, foto, dan suara butuh analisis nonteks. |
| Infrastruktur & TKT 6 | 29 Pytest lulus, *P95* 52,52 ms, ekstensi teruji di `/simulasi-wa`. | Di `web.whatsapp.com` terpengaruh TLS, perubahan DOM, serta UAT. |

Sumber: Sintesis Evaluasi Eksperimen dan Pengujian Purwarupa (2026).

## 4.6 Sintesis Penyelesaian Rumusan Masalah dan Pencapaian Tujuan Penelitian

Implementasi Bab III dan hasil pengujian Subbab 4.1 hingga 4.5 membuktikan ketiga Rumusan Masalah (Subbab 1.2) terjawab tuntas melalui ketiga Tujuan Penelitian (Subbab 1.4). Kinerja `LinearSVC` terkalibrasi menyatu dengan aturan keamanan, web *Cek Pesan Pajak*, dan ekstensi *WhatsApp Web* sebagaimana tersaji pada Tabel 4.3 berikut.

Tabel 4.3 Matriks Penyelesaian Rumusan Masalah melalui Tujuan, Implementasi, dan Hasil Penelitian

| Rumusan Masalah & Tujuan | Implementasi (Bab III) | Hasil Pengujian (Bab IV) | Dampak Penyelesaian Masalah |
| :--- | :--- | :--- | :--- |
| **RM 1 & Tujuan 1:** Surat tiruan, `.apk`, dan tautan palsu sulit dikenali. | 260 teks pajak + 904 SMS; `token_apk`/`token_url`; Sastrawi; TF-IDF 3.000; XAI; `.apk`. | *F1* CV 97,16% (vs 95,81% tanpa token, 95,94% *unigram*); `idx=960` (`0,424`) naik `TINGGI`. | Pola penipuan tampil sebagai sorotan visual dan alasan awam, bukan tebakan manual. |
| **RM 2 & Tujuan 2:** *Keyword bias* serta belum ada tolok ukur terkalibrasi. | Korpus seimbang; 10-*Fold* CV 36 kandidat; *Platt scaling*; uji 4A, 4B, 4C. | Pajak naik 42,22% ke 95,56% (`20/21` aman); CV 98,17%; *Brier* `0,02542`; 110,89× cepat; `idx=1003` (`0,787`); 2.519 baris 96,03%. | Siaran resmi DJP aman, *alert fatigue* turun, dan model mudah diperbarui cepat. |
| **RM 3 & Tujuan 3:** Absennya verifikasi instan di *WhatsApp Web* berpenjelasan awam. | `LinearSVC` Platt, `.apk`, dan `pajak.go.id` di FastAPI, web 3 tab, dan ekstensi. | 29 Pytest lulus (7,88 detik); API 35,651 ms (*P95* 52,524 ms); web (`92%`) & ekstensi (`84%`) tandai `.apk`, `idx=1082` `WASPADA`. | Warga cek pesan seketika via web atau obrolan tanpa salin manual (TKT 6). |

Sumber: Sintesis Ketercapaian Rumusan Masalah, Tujuan, dan Hasil Penelitian (2026).
