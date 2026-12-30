# BAB V KESIMPULAN

## 5.1 Kesimpulan

Penelitian ini menjawab ketiga butir Rumusan Masalah pada Subbab 1.2 melalui Tujuan Penelitian pada Subbab 1.4 berdasarkan eksperimen dengan *random seed* `random_state=42`. Seluruh temuan bersumber dari korpus 1.159 teks unik (77,57% SMS umum 2016 serta 22,43% pesan pajak) dan validasi prototipe lokal pada butir berikut:

1. Rumusan Masalah 1 dan Tujuan 1 tercapai lewat penyusunan 260 pesan pajak berimbang dari 65 sumber publik 2021–2026 (130 *phishing* 12 modus, 130 aman) bersama 904 SMS umum menjadi 1.159 teks unik. Uji *ablation* menetapkan setelan utama menurut CV `LinearSVC` (97,16%, turun ke 95,81% tanpa token entitas; Sastrawi bergeser 0,0006 poin), yang memisahkan `.apk` serta tautan tiruan dan menopang alasan awam.

2. Rumusan Masalah 2 dan Tujuan 2 menempatkan `LinearSVC` (`C=2.0`) sebagai model utama dengan *F1-Score* 10-*Fold* CV 97,16% (± 2,41%) versus 94,07% (± 2,92%) pada *Random Forest*. Model tersebut terlatih 110,89 kali lebih cepat dan unggul pada korpus diperluas (96,03% melawan 92,46%). Selisih akurasi *holdout* (`n = 232`) tidak bermakna (95,69% vs 96,55%; McNemar p = 0,7266). Meski begitu, `LinearSVC` lebih terkalibrasi (*Brier* 0,02542 vs 0,04214; zona ragu 9,48% vs 25,43%) sehingga menekan *alert fatigue* dan menangkap `idx=1003`.

3. Uji kontrol dalam Rumusan Masalah 2 dan Tujuan 2 membuktikan korpus pajak berimbang menekan *keyword bias*. Pelatihan 712 SMS umum saja hanya memberi akurasi 42,22% untuk `LinearSVC` pada 45 pesan pajak (11/21 aman terblokir) dan 33,33% untuk *Random Forest*. Penambahan korpus seimbang mengangkat keduanya ke 95,56% (20/21 aman lolos), sedangkan *zero-shot* 1.360 pesan eksternal mencatat *Recall* 80,28% dan presisi 40,99% (`FP=416`).

4. Rumusan Masalah 3 dan Tujuan 3 terwujud lewat prototipe terpadu yang memadukan `LinearSVC` Platt, aturan `.apk`, dan *guardrail* `is_official_djp_domain` pada FastAPI, web *Cek Pesan Pajak* tiga tab (*Cek Pesan*, *Web Resmi & Ciri Scam*, *Darurat .apk*), serta ekstensi *WhatsApp Web* (*Manifest V3*). Sebanyak 31 uji Pytest lulus dalam 7,26 detik (`POST /predict` 34,427 ms; *P95* 51,360 ms). Aturan `.apk` menaikkan `idx=960` ke `TINGGI`, sedangkan *guardrail* domain resmi menahan `idx=1082` di status `WASPADA` (TKT Level 6).

## 5.2 Saran

Rekomendasi berikut diturunkan langsung dari keterbatasan nyata pada Bab IV, yakni penurunan presisi lintas korpus, batas fitur leksikal tanpa tautan, dan pengujian pada simulasi lokal. Saran ini ditujukan bagi peneliti lanjutan serta pengelola layanan publik perpajakan menuju TKT Level 7 melalui ketiga usulan pengembangan berikut:

1. Pada uji *zero-shot* Tahap 4B, presisi `LinearSVC` turun ke 40,99% (`FP = 416`) akibat pergeseran gaya antarkorpus dan antarperiode. Korpus latih perlu diperbarui berkala memakai siaran resmi *Coretax* mutakhir serta pesan penipuan aduan warga. Himpunan uji pajak perlu diperluas melampaui 45 pesan, disertai normalisasi artefak seperti `nama1` dan `2016`.

2. Kesalahan `idx=314` dan `idx=102` memperlihatkan batas fitur leksikal TF-IDF pada permintaan transfer tanpa tautan maupun `.apk`. Studi lanjutan dapat menguji model kontekstual seperti IndoBERT sambil menjaga latensi di bawah 50 ms. Ambang peluang 0,50 sampai 0,74 perlu ditinjau ulang agar `idx=1082` tidak menerima peringatan, di samping menelaah lampiran gambar pada Subbab 1.3.

3. Latensi baru diukur lewat `TestClient` *in-process*, sedangkan ekstensi baru berjalan pada simulasi DOM `/simulasi-wa`. Tahap berikutnya perlu mengukur latensi jaringan nyata, menguji ekstensi pada `web.whatsapp.com`, serta memelihara selektor DOM `content.js`. *User Acceptance Testing* bersama wajib pajak turut dibutuhkan untuk menguji keterbacaan alasan awam menuju TKT Level 7.
