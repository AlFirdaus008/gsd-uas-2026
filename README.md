# EduGuard: Project Overview dan Project Requirements

UAS Graf Sains Data, S1 Sains Data, FMIPA, Universitas Negeri Surabaya  
Semester Gasal 2026/2027 | Tim 4 orang | Revisi 2, 1 Desember 2026

Dokumen ini menjadi pegangan kerja kelompok dan acuan pengisian proposal. Persetujuan judul, pengolahan OULAD, pembuatan dataset UNESA, pelatihan model, dan validasi pada data mahasiswa UNESA belum dinyatakan selesai.

## 1. Project overview

### 1.1 Apa yang akan dibuat

EduGuard adalah proyek penelitian untuk memprediksi risiko seorang mahasiswa **gagal atau mengundurkan diri dari satu modul**, berdasarkan aktivitas belajar yang sudah tercatat. Tim menggunakan OULAD untuk menguji model dan menyajikan hasilnya melalui Jupyter Notebook, tabel evaluasi, visualisasi, dan laporan UAS.

Satu mahasiswa dapat mengambil beberapa modul. Karena hasilnya bisa berbeda pada setiap modul, satu prediksi berlaku untuk satu **enrollment**: kombinasi mahasiswa, modul, dan periode penyelenggaraannya. Istilah _presentation_ pada OULAD berarti periode penyelenggaraan modul.

Rancangan judul proposal tetap:

> EduGuard: Deteksi Dini Risiko Kegagalan Akademik Mahasiswa Menggunakan Heterogeneous Graph Neural Network sebagai Prototipe Pendukung Early Warning System UNESA.

Dalam proposal, frasa “risiko kegagalan akademik” harus dijelaskan melalui label di bawah. `Withdrawn` dapat terjadi karena berbagai alasan; label tersebut tidak membuktikan rendahnya kemampuan mahasiswa atau putus kuliah dari universitas.

| Keputusan yang sudah disepakati | Batas pekerjaan                                                                |
| ------------------------------- | ------------------------------------------------------------------------------ |
| Keluaran utama                  | Notebook eksperimen, dataset olahan, visualisasi, dan laporan penelitian       |
| Masalah graf                    | Node Prediction, berupa klasifikasi node Enrollment                            |
| Target kelas `1`                | Hasil akhir `Fail` atau `Withdrawn`                                            |
| Target kelas `0`                | Hasil akhir `Pass` atau `Distinction`                                          |
| Waktu prediksi                  | Hari ke-28, 56, dan 84 sejak awal presentation                                 |
| Data eksperimen                 | OULAD dari The Open University, Inggris                                        |
| Dataset tambahan                | Rencana scraping kurikulum satu prodi, yaitu S1 Sains Data UNESA               |
| Batas integrasi                 | Eksperimen OULAD dan dataset kurikulum UNESA dikerjakan serta dinilai terpisah |
| Dashboard                       | Pengembangan opsional setelah keluaran utama selesai                           |

### 1.2 Bagaimana penelitian berjalan

Tim mengambil data yang tersedia sampai hari pengamatan, membentuk graf, lalu memprediksi outcome akhir enrollment. Pada evaluasi hari ke-28, misalnya, aktivitas hari ke-29 dan seterusnya tidak boleh masuk ke input. Outcome akhir digunakan kemudian untuk menilai prediksi.

Graf menghubungkan mahasiswa, enrollment, penyelenggaraan modul, sumber belajar, dan asesmen. GNN mempelajari hubungan tersebut. Tim membandingkannya dengan model tabular yang memperoleh ringkasan informasi sebanding. Perbandingan ini menguji apakah hubungan dalam graf memberi manfaat di luar fitur aktivitas biasa.

Satu pertanyaan penelitian untuk proposal:

> Bagaimana kemampuan heterogeneous GNN dalam mendeteksi mahasiswa yang berisiko gagal atau mengundurkan diri dari suatu mata kuliah dibandingkan model tabular, berdasarkan data awal perkuliahan?

Tujuan penelitian:

1. Menyiapkan data OULAD, definisi fitur, dan aturan waktu yang dapat diperiksa ulang.
2. Membentuk heterogeneous graph dengan Enrollment sebagai node target.
3. Melatih baseline dan GNN pada pembagian data serta batas waktu yang sama.
4. Melaporkan hasil pengujian, kesalahan prediksi, dan pemeriksaan kebocoran data.
5. Menyusun dataset kurikulum publik S1 Sains Data UNESA sebagai kontribusi tambahan, jika proses akuisisinya berhasil.

### 1.3 Apa yang harus terlihat pada hasil akhir

| Keluaran          | Isi yang harus tersedia                                                                                            |
| ----------------- | ------------------------------------------------------------------------------------------------------------------ |
| Data olahan OULAD | Daftar enrollment, fitur pada tiap batas waktu, label terpisah, serta pembagian train/validation/test              |
| Graf              | Tabel node dan edge, aturan pembentukan, jumlah masing-masing tipe, dan gambar ontologi                            |
| Model             | Notebook baseline dan GNN, konfigurasi pelatihan, bobot model bila disimpan, serta catatan seed                    |
| Prediksi          | Kunci enrollment, cutoff, model, seed, skor risiko, threshold, kelas prediksi, dan label aktual untuk evaluasi     |
| Evaluasi          | Metrik setiap model pada setiap cutoff, confusion matrix, ukuran sampel, dan pemeriksaan leakage                   |
| Dataset UNESA     | Jika selesai: tabel mata kuliah, arsip sumber, riwayat cleaning, data dictionary, dan laporan pemeriksaan kualitas |
| Dokumen UAS       | Proposal, laporan kemajuan, laporan akhir, bahan presentasi, README, serta formulir penggunaan AI                  |

Skor risiko merupakan keluaran model. Skor itu baru boleh disebut probabilitas yang terkalibrasi jika tim menjalankan dan memeriksa kalibrasinya. Keberhasilan proyek dinilai dari kelengkapan dan ketepatan eksperimen; hasil GNN yang kalah dari baseline tetap harus dilaporkan.

## 2. Hubungan dengan SIKAT, VINESA, dan UNESA

Berita resmi UNESA pada 14 Juli 2026 melaporkan peluncuran Sistem Informasi Kinerja Akademik Terintegrasi (SIKAT) pada 13 Juli 2026. SIKAT memiliki fungsi early warning untuk membantu mengenali hambatan studi dan mendukung intervensi. [Berita SIKAT UNESA](https://www.unesa.ac.id/unesa-luncurkan-sikat-punya-fungsi-early-warning-system-untuk-deteksi-dini-hambatan-studi-mahasiswa).

VINESA merupakan LMS UNESA untuk kegiatan pembelajaran. UNESA menjelaskan fungsi pengelolaan materi, evaluasi, dan komunikasi pada layanan e-learning-nya. Aktivitas pada LMS menjadi alasan relevansi kajian learning analytics ini. [Berita VINESA](https://unesa.ac.id/tingkatkan-kualitas-pembelajaran-daring-dan-dorong-pemeringkatan-kampus-unesa-adakan-workshop-optimalisasi-pembelajaran-melalui-vinesa/), [layanan e-learning UNESA](https://www.unesa.ac.id/page/id/e-learning).

EduGuard memakai konteks tersebut sebagai latar belakang penelitian. Belum ada akses yang dibuktikan ke data individual SIKAT, VINESA, atau SIAKADU. Belum ada integrasi sistem atau pengujian pada mahasiswa UNESA. Karena itu, hasil eksperimen harus disebut **hasil pada OULAD**. Pengujian lokal kelak membutuhkan data berizin dan evaluasi tersendiri.

Dataset kurikulum UNESA pada bagian 6 berisi metadata mata kuliah. Data itu tidak menyediakan aktivitas belajar atau outcome individual yang diperlukan untuk memvalidasi prediksi risiko mahasiswa.

## 3. Project requirements resmi UAS

Ketentuan berikut berasal dari `UAS-GSD26.pdf` ([UAS], 2 halaman) dan `GSD_Template-Proposal.docx.pdf` ([TPL], 3 halaman, versi 25/11/2026). Bagian 4–10 memuat rancangan pelaksanaan EduGuard; pilihan teknis di sana bukan ketentuan tambahan dari dosen.

### 3.1 Ketentuan umum, tahapan, dan dataset

| ID  | Ketentuan resmi                                                                                                                                                          | Sumber                       |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------- |
| R01 | Mata kuliah Graf Sains Data, 3 SKS; UAS berupa proyek tim pada minggu ke-13–16 semester Gasal 2026/2027.                                                                 | [UAS] hlm. 1                 |
| R02 | Kelompok beranggotakan 4–5 orang. Bentuk tim 5 orang jika tersisa jumlah ganjil.                                                                                         | [UAS] hlm. 1                 |
| R03 | Tautan pengumpulan tahapan ujian disediakan melalui Google Classroom; pada naskah disebut menyusul.                                                                      | [UAS] hlm. 1                 |
| R04 | Seluruh tim wajib mengisi formulir pernyataan penggunaan Generative/Agentic AI dan mengunggahnya bersama laporan akhir.                                                  | [UAS] hlm. 1                 |
| R05 | Tim menulis dan memaparkan usulan judul. Judul harus disetujui sebelum proses pengerjaan proyek.                                                                         | [UAS] §1                     |
| R06 | Tim melaporkan progres mingguan. Naskah juga menetapkan satu tahapan pelaporan kemajuan formal melalui Google Classroom.                                                 | [UAS] §1, §2.2               |
| R07 | Pada seminar hasil, tim mempresentasikan pekerjaan, mengunggah soft copy, dan menyerahkan hardcopy laporan akhir kepada dosen.                                           | [UAS] §1                     |
| R08 | Tim menentukan masalah dan dataset tabular/graf yang akan dimodelkan menjadi graf pengetahuan.                                                                           | [UAS] §2.1                   |
| R09 | Jenis masalah dipilih sesuai template: Node Prediction, Node Regression, atau Link Prediction.                                                                           | [UAS] §2.1; [TPL] hlm. 1     |
| R10 | Dataset topik tersedia melalui repositori publik atau sumber primer; contoh: SNAP, konect, dan Kaggle.                                                                   | [UAS] §2.1                   |
| R11 | Topik/judul proyek belum pernah dipakai pada kontes/kompetisi Pembelajaran Mesin, Data Mining, atau sejenisnya, baik secara tulisan maupun karya.                        | [UAS] §2.1                   |
| R12 | Tema Sport Science atau Kependidikan Dasar/Menengah/Tinggi mendapat nilai plus.                                                                                          | [UAS] §2.1                   |
| R13 | Tim wajib membuat laman proyek di GitHub dan memasukkan tautannya pada pengumpulan kemajuan.                                                                             | [UAS] §2.2                   |
| R14 | Setiap anggota wajib tergabung dalam repositori proyek.                                                                                                                  | [UAS] §2.2                   |
| R15 | Repositori sekurang-kurangnya memuat seluruh source code yang digunakan dalam Jupyter Notebook.                                                                          | [UAS] §2.2                   |
| R16 | Repositori memuat dokumentasi singkat proyek dalam `README.md`.                                                                                                          | [UAS] §2.2                   |
| R17 | Repositori memuat visualisasi mentah dalam notebook atau folder output yang memperlihatkan tahapan eksplorasi/corat-coret pengerjaan.                                    | [UAS] §2.2                   |
| R18 | Ketepatan waktu progres dinilai dari waktu commit terakhir pada branch `main`.                                                                                           | [UAS] §2.2                   |
| R19 | Tim yang menyusun dataset sendiri melalui scraping, cleaning, dan archiving mendapat nilai tambahan.                                                                     | [UAS] §3                     |
| R20 | Jika dataset sesuai ruang lingkup Indonesia tidak ditemukan, tim boleh memakai dataset bertopik sama dari negara lain.                                                   | [UAS] §3                     |
| R21 | Pilihan sumber dataset: Kaggle, Zenodo, HuggingFace, Dataverse, IEEE DataPort, dan Google Dataset Search. Naskah/template juga menyebut SNAP, konect, dan sumber primer. | [UAS] §2.1, §3; [TPL] hlm. 2 |

R12 dan R19 merupakan peluang nilai tambahan. R20 merupakan izin bersyarat. Untuk EduGuard, tim perlu mencatat penelusuran dataset Indonesia dan alasan memakai OULAD. Pemenuhan R11 juga masih harus diperiksa; penggunaan OULAD tidak membuktikan dengan sendirinya bahwa topik memenuhi ketentuan kompetisi tersebut.

Dosen pada naskah UAS: Ibnu Febry Kurniawan, S.Kom., M.Sc., Ph.D.; Dr. Atik Wintarti, M.Kom.; dan Yuni Rosita Dewi, S.Si., M.Si.

### 3.2 Semua isian template proposal

| Bagian template                  | Persyaratan isi                                                                                                                                |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| Identitas                        | Kelas, Ketua (Nama/NIM), Anggota 1–3 (Nama/NIM), dan URL GitHub proyek                                                                         |
| Judul dan status                 | Judul; pilihan Permasalahan Graf; Revisi? Ya/Tidak sesuai kondisi. Hapus teks petunjuk dalam tanda kurung pada kolom revisi saat submit.       |
| Pertanyaan penelitian            | Satu pertanyaan terbuka yang dijawab melalui implementasi GNN                                                                                  |
| Deskripsi Rumusan masalah        | Latar belakang/alasan/arti penting masalah; urgensi; alasan belum terselesaikan; tantangan penyelesaian                                        |
| Tujuan penelitian (Objectives)   | Tahapan atau target penyelesaian                                                                                                               |
| Referensi penelitian             | 4–5 penelitian terdahulu berupa jurnal internasional, penerbit selain MDPI, terbit tahun 2020 atau lebih baru. Cantumkan judul dan tautan DOI. |
| Sumber dataset                   | Proses akuisisi atau URL sumber. Jika data sudah berbentuk graf, template membolehkan pengayaan fitur atau integrasi data pendukung.           |
| Deskripsi awal fitur dataset     | Nama atribut, deskripsi, dan tipe data                                                                                                         |
| Aspek khusus dari dataset        | Sparsity beserta persentase; imbalance beserta rasio; outlier, sebaran, dan karakteristik lain                                                 |
| Jenis simpul dan busur           | Jenis dan jumlah tipe node serta edge                                                                                                          |
| Fitur simpul dan Jumlah Fitur    | Atribut tiap tipe node dan dimensi fiturnya                                                                                                    |
| Ilustrasi ontologi/topologi      | Gambar hubungan antartipe node                                                                                                                 |
| Desain pra-proses                | Modul ekstraksi fitur, misalnya Linear/MLP; tulis `in_dim` dan `out_dim` jika digunakan                                                        |
| Alasan desain pra-proses         | Alasan pemilihan modul                                                                                                                         |
| Desain MESSAGE dan alasannya     | Modul message passing serta alasan pemilihannya; Linear, BatchNorm, Attention adalah contoh pada template                                      |
| Lapisan GNN dan alasannya        | Operator, jumlah layer, ada/tidaknya skip connection, dan alasan desain                                                                        |
| Desain post-proses dan alasannya | Modul inferensi beserta dimensi input/output jika digunakan; lengkapi alasan desain                                                            |
| Ilustrasi arsitektur             | Gambar arsitektur model GNN                                                                                                                    |
| Langkah Pengerjaan               | Gambaran awal pelatihan, metrik evaluasi, dan kategori Inductive atau Transductive Learning                                                    |

Petunjuk pada kolom “Alasan desain post-proses” mengulang arahan ekstraksi fitur. Pengisian yang diusulkan: jelaskan modul, dimensi, dan alasan kepala klasifikasi. Template juga menautkan [GNN Design Space](https://raw.githubusercontent.com/snap-stanford/GraphGym/master/docs/overview.png). Diagram Mermaid pada overview perlu diekspor menjadi gambar untuk dimasukkan ke template.

### 3.3 Aspek penilaian resmi

Enam aspek penilaian: kedalaman materi; kejelasan akuisisi, wrangling, dan pra-proses; ketelitian desain GNN; kualitas visualisasi dan narasi data; kedisiplinan waktu; serta kontribusi dataset baru. Naskah tidak mencantumkan bobot angka.

Kedua PDF juga tidak menetapkan minimum akurasi/F1, jumlah layer, arsitektur GNN tertentu, jumlah record scraping, atau kewajiban dashboard. Target teknis berikut merupakan rancangan tim.

## 4. Persyaratan pelaksanaan EduGuard

Setiap baris di bawah menghubungkan pekerjaan dengan bukti selesai. Keluaran yang masih kosong harus ditandai belum selesai dalam laporan kemajuan.

| ID  | Pekerjaan                  | Bukti selesai / acceptance criteria                                                                                                        | Penanggung jawab          |
| --- | -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------- |
| E01 | Akuisisi OULAD             | Tujuh tabel terbaca; URL, waktu unduh, lisensi, checksum, dan jumlah baris dicatat                                                         | Orang 2                   |
| E02 | Pemeriksaan data           | Data dictionary, validasi kunci/join, missingness, distribusi label, sparsity, imbalance, dan outlier tersedia sebagai angka/grafik aktual | Orang 2                   |
| E03 | Penetapan target dan split | Aturan kelas, eligibility, cohort, pemisahan mahasiswa, serta waktu tersedianya label tertulis dan menghasilkan manifest split             | Orang 3 dan 4             |
| E04 | Pembuatan fitur temporal   | Dataset hari 28/56/84 tersedia; seluruh fitur mengikuti cutoff; encoder dan scaler hanya di-fit pada train                                 | Orang 3                   |
| E05 | Pembentukan graf           | Lima tipe node dan enam relasi maju beserta reverse konsisten dengan tensor; jumlah node/edge per split dan cutoff dilaporkan              | Orang 3                   |
| E06 | Baseline                   | Majority predictor, Logistic Regression, gradient boosting, dan MLP menghasilkan prediksi pada sampel uji yang sama                        | Orang 4                   |
| E07 | GNN                        | Notebook melatih Heterogeneous GraphSAGE; arsitektur, konfigurasi, seed, dan pilihan model tersimpan                                       | Orang 4                   |
| E08 | Evaluasi                   | Metrik tiap model pada tiga cutoff, confusion matrix, serta mean dan simpangan baku dari tiga seed tersedia                                | Orang 4                   |
| E09 | Audit leakage              | Pemeriksaan pada bagian 9 lulus atau kegagalannya diselesaikan sebelum hasil dipakai                                                       | Orang 3 dan 4             |
| E10 | Dataset kurikulum UNESA    | Jika berhasil: CSV/JSON, satu versi kurikulum, arsip sumber, catatan cleaning, dan verifikasi record tersedia                              | Orang 2                   |
| E11 | Penulisan proposal         | Semua kolom template, empat–lima jurnal yang memenuhi syarat, gambar ontologi, dan gambar arsitektur terisi                                | Semua; integrasi Orang 1  |
| E12 | Reproduksi eksperimen      | Anggota lain dapat menjalankan notebook dengan petunjuk README dan memperoleh keluaran sesuai prosedur yang ditulis                        | Semua                     |
| E13 | Penyerahan UAS             | Bukti pengumpulan, commit `main`, presentasi, laporan, dan formulir AI tersedia sesuai tahap resmi                                         | Semua; koordinasi Orang 1 |

HGT/R-GCN, node kategori demografi, kalibrasi, dan dashboard masuk daftar pengembangan opsional. Pengembangan itu dikerjakan setelah E01–E09 dapat dijalankan. E10 merupakan target kontribusi tambahan; hasilnya tidak menjadi syarat agar eksperimen OULAD dapat dievaluasi.

## 5. Dataset utama dan pengolahannya

### 5.1 OULAD dan kunci penggabungan

OULAD memuat data anonim dari The Open University pada 2013–2014. Presentation `B` dimulai pada Februari dan `J` pada Oktober. Data tersedia dalam tujuh tabel CSV dengan lisensi CC BY 4.0. Angka 32.593 baris `studentInfo` perlu dibedakan dari jumlah mahasiswa unik; keduanya dihitung ulang saat akuisisi. [Dokumentasi OULAD](https://research.stem.open.ac.uk/ouanalyse/dataset/), [paper sumber](https://pmc.ncbi.nlm.nih.gov/articles/PMC5704676/).

| Tabel                 | Atribut awal dan tipe pembacaan                                                                                                                                                                                                    | Pemakaian                     |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------- |
| `studentInfo`         | `id_student`: ID; `code_module`, `code_presentation`: kategori; `gender`, `region`, `highest_education`, `imd_band`, `age_band`, `disability`: kategori; `num_of_prev_attempts`, `studied_credits`: numerik; `final_result`: label | Profil enrollment dan outcome |
| `studentRegistration` | Tiga kunci enrollment; `date_registration`, `date_unregistration`: hari relatif, nullable                                                                                                                                          | Registrasi dan eligibility    |
| `courses`             | Dua kunci presentation; `module_presentation_length`: numerik                                                                                                                                                                      | Penyelenggaraan modul         |
| `vle`                 | Dua kunci presentation; `id_site`: ID; `activity_type`: kategori; `week_from`, `week_to`: numerik nullable                                                                                                                         | Resource                      |
| `studentVle`          | Tiga kunci enrollment; `id_site`: ID; `date`: hari relatif; `sum_click`: numerik                                                                                                                                                   | Aktivitas harian              |
| `assessments`         | Dua kunci presentation; `id_assessment`: ID; `assessment_type`: kategori; `date`: tenggat nullable; `weight`: numerik                                                                                                              | Metadata asesmen              |
| `studentAssessment`   | `id_assessment`, `id_student`: ID; `date_submitted`: hari relatif; `is_banked`: biner; `score`: numerik nullable                                                                                                                   | Pengumpulan dan nilai         |

[Rincian skema sumber](https://research.stem.open.ac.uk/ouanalyse/open-dataset-more/). Tipe pembacaan di atas perlu dikonfirmasi dari file aktual. ID numerik dipakai sebagai kunci, bukan fitur kontinu.

Gunakan kunci enrollment `(id_student, code_module, code_presentation)` dan kunci presentation `(code_module, code_presentation)`. Hubungkan `studentAssessment` ke metadata `assessments` dahulu untuk mengetahui presentation yang tepat. Periksa pasangan `id_site` dan presentation saat menghubungkan resource. Join hanya berdasarkan `id_student` dapat menggandakan atau mencampur record antar-enrollment.

### 5.2 EDA yang harus menghasilkan angka

Notebook EDA harus melaporkan jumlah mahasiswa unik, enrollment, presentation, resource, asesmen, dan interaksi sebelum/sesudah filter. Periksa keunikan kunci, duplikasi, record tanpa pasangan, serta jumlah baris sebelum/sesudah join.

Hitung missing value per kolom; jumlah tiap kelas; rasio mayoritas/minoritas; sebaran klik, hari aktif, dan degree; serta outlier. Outlier yang valid tidak dihapus hanya karena besar. Semua keputusan pembersihan dicatat.

Untuk relasi enrollment–resource, definisikan:

`sparsity (%) = 100 × (1 − jumlah pasangan unik teramati / jumlah pasangan yang mungkin)`

Denominator hanya mencakup enrollment eligible dan resource tersedia dalam presentation yang sama pada cutoff tersebut. Nyatakan cara menentukan resource tersedia. Hitung per split dan cutoff; sparsity graf berbeda dari persentase nilai nol pada fitur tabular. Untuk imbalance, tulis jumlah kedua kelas dan rasio mayoritas/minoritas. Jika salah satu kelas kosong, tandai rasio/metrik terkait tidak terdefinisi.

### 5.3 Aturan waktu dan fitur

Satu snapshot berisi keadaan data sampai `t`, dengan `t` bernilai 28, 56, atau 84 hari. Ketiga snapshot enrollment tetap mengikuti pembagian split yang sama. Enrollment masuk populasi prediksi jika sudah terdaftar pada `t` dan belum mengundurkan diri pada/sebelum `t`.

Aturan awal eligibility: `date_registration ≤ t` dan `date_unregistration` kosong atau `> t`. Record dengan tanggal registrasi missing dipisahkan untuk pemeriksaan; jangan menebak tanggalnya. Bila belum dapat dipastikan eligible, keluarkan dari analisis utama dan laporkan jumlahnya. `date_unregistration` hanya dipakai untuk filter populasi dan audit, tidak menjadi fitur.

`date_submitted` menunjukkan waktu submit, bukan waktu nilai diumumkan. Model minimum tidak memakai `score` atau riwayat lintas presentation. Submit eligible harus memiliki `date_submitted ≤ t` dan `is_banked = 0`; record bernilai banked dikeluarkan dari hitungan submit dan edge pengumpulan. `is_banked` tidak menjadi fitur. Eksperimen nilai memerlukan asumsi ketersediaan dan analisis tambahan.

Rancangan fitur Enrollment:

| Kelompok            | Fitur yang dihitung sampai `t`                                                                                    |
| ------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Riwayat/registrasi  | Jumlah percobaan sebelumnya, kredit yang sedang dipelajari, hari registrasi                                       |
| Aktivitas VLE       | Log total klik, jumlah hari aktif, jumlah resource unik, hari sejak aktivitas terakhir, indikator tanpa aktivitas |
| Pengumpulan asesmen | Jumlah asesmen disubmit, rasio terlambat, indikator tanpa submit, indikator rasio terlambat tidak dapat dihitung  |
| Kategori            | `age_band`, `region`, `highest_education` dari enrollment bersangkutan                                            |

Rasio terlambat dihitung hanya dari submit dengan tenggat diketahui dan `date_submitted ≤ t`. Jika tidak ada pembagi yang sah, isi nol beserta indikator “tidak dapat dihitung”. Recency tanpa aktivitas juga diisi nol beserta indikator tanpa aktivitas. Untuk konfigurasi awal ini terdapat **12 komponen numerik/indikator** sebelum encoding kategori.

Fit imputasi, scaling, vocabulary kategori, dan bobot kelas pada train. Gunakan kategori missing dan unknown yang berbeda. Nilai jumlah kategori dan dimensi akhir dicatat dari encoder aktual. `gender`, `disability`, dan `imd_band` tidak masuk konfigurasi minimum; IMD Inggris tidak dipetakan ke kondisi sosial Indonesia.

## 6. Dataset tambahan: kurikulum S1 Sains Data UNESA

### 6.1 Sumber dan batas pengambilan

Rencana akuisisi memakai halaman resmi [Kurikulum Transformasi S1 Sains Data 2024–2028](https://sindig.unesa.ac.id/kurikulum/s1-sains-data?id_kurikulum=11d182c4-9108-09b5-feea-914133687dbc). Pemeriksaan awal sumber menemukan tabel kode, nama mata kuliah, SKS, dan kelompok semester. Halaman berparameter versi dipilih agar hasil pengambilan tidak tercampur dengan kurikulum lain.

Status pemeriksaan ini adalah **sumber telah ditinjau; dataset scraping belum dibuat**. Tim mengambil satu prodi dan satu versi kurikulum tersebut. Target cakupan adalah seluruh baris mata kuliah yang ditampilkan pada versi yang dipilih; jumlah record baru ditulis setelah akuisisi dan pemeriksaan duplikasi.

### 6.2 Bentuk data yang dituju

| Kolom                            | Isi dan aturan                                                                                                         |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `program_studi`                  | S1 Sains Data                                                                                                          |
| `versi_kurikulum`                | Label versi sesuai halaman sumber                                                                                      |
| `semester`                       | Kelompok semester tempat baris mata kuliah ditampilkan                                                                 |
| `kode_mk`                        | Kode mata kuliah, disimpan sebagai teks                                                                                |
| `nama_mk`                        | Nama sesuai sumber, dengan spasi/karakter dibersihkan                                                                  |
| `sks`                            | SKS numerik jika dapat dibaca; null jika tidak tersedia                                                                |
| `jenis_baris`, `kelompok_sumber` | Penanda mata kuliah/paket/alternatif kegiatan dan label kelompok sesuai sumber; gunakan status belum pasti jika ambigu |
| `source_row`                     | Urutan baris dalam arsip sumber, untuk melacak record yang perlu diperiksa                                             |
| `source_url`                     | URL halaman versi kurikulum                                                                                            |
| `retrieved_at`                   | Waktu pengambilan beserta zona waktu                                                                                   |
| `content_hash`                   | Checksum arsip sumber                                                                                                  |

Satu record mewakili satu baris penempatan mata kuliah atau paket kegiatan pada satu semester dalam versi kurikulum. Periksa kandidat kunci `(program_studi, versi_kurikulum, semester, kode_mk)`; gunakan `source_row` untuk penelusuran jika ada kemunculan ganda yang sah. Informasi yang tidak tersedia disimpan sebagai null. Prasyarat mata kuliah tidak dibuat sebagai relasi jika sumber tidak menyatakannya.

Sumber juga memuat alternatif agama, paket MBKM, dan pilihan kegiatan. Pertahankan kode yang memakai karakter pengganti sebagai teks; jangan mengubahnya menjadi kode mata kuliah rekaan. Tandai paket/alternatif dan jangan menjumlahkan semuanya sebagai beban wajib satu mahasiswa. Kolom “Wajib?” yang kosong tidak cukup untuk menetapkan mata kuliah wajib atau pilihan.

### 6.3 Pekerjaan dan bukti selesai

1. Simpan URL versi, waktu akses, dan catatan batas pengambilan dari halaman publik.
2. Ambil tabel dengan permintaan yang wajar; arsipkan sumber yang boleh disimpan beserta checksum.
3. Pisahkan data mentah dan hasil cleaning. Catat normalisasi teks, konversi angka, baris gagal dibaca, dan penanganan duplikasi.
4. Cocokkan seluruh record hasil ekstraksi dengan tabel sumber untuk cakupan satu halaman kurikulum ini. Catat baris yang belum dapat dipastikan.
5. Ekspor CSV/JSON, data dictionary, manifest sumber, serta laporan jumlah record, missingness, duplikasi, dan hasil pencocokan.

Dataset dinyatakan selesai ketika kelima bukti tersebut tersedia dan record yang disajikan dapat ditelusuri ke sumber. Jika akuisisi gagal atau hasil belum diverifikasi, tulis status dan kendalanya. Pemeriksaan halaman pada penyusunan overview tidak dihitung sebagai penyelesaian E10.

### 6.4 Penggunaan dalam proyek

Dataset ini menunjukkan proses penyusunan data lokal melalui scraping, cleaning, dan archiving sesuai peluang nilai tambahan UAS. Tim dapat membuat graf konteks `ProgramStudi → menawarkan → MataKuliah` sebagai dokumentasi tambahan.

Simpan artefaknya terpisah dari OULAD. Jangan menyamakan kode modul anonim OULAD dengan mata kuliah UNESA atau membuat hubungan identitas mahasiswa antardataset. Klaim manfaat prediktif maupun validasi mahasiswa UNESA memerlukan data dan eksperimen lain.

## 7. Desain graf dan GNN

Bagian ini menetapkan rancangan awal implementasi E04–E07. Dimensi 64, jumlah layer, dan pilihan operator merupakan usulan teknis; jumlah node/edge aktual menunggu pengolahan data.

### 7.1 Node dan relasi

| Tipe node            | Kunci                            | Input awal                                        |
| -------------------- | -------------------------------- | ------------------------------------------------- |
| `Student`            | `id_student`                     | Fitur konstan, tanpa embedding ID terlatih        |
| `Enrollment`         | Mahasiswa + modul + presentation | Fitur pada bagian 5.3; target disimpan terpisah   |
| `ModulePresentation` | Modul + presentation             | Panjang presentation, kategori modul, musim B/J   |
| `LearningResource`   | Presentation + `id_site`         | Jenis aktivitas dan metadata minggu yang tersedia |
| `Assessment`         | Presentation + `id_assessment`   | Jenis, tenggat, bobot, dan penanda missing        |

Atribut yang dapat berubah antar-enrollment ditempatkan pada Enrollment. Student menghubungkan enrollment milik orang yang sama dalam cohort yang diizinkan; riwayat presentation lain tidak dimasukkan ke konfigurasi minimum.

Enam relasi maju:

1. Student → memiliki → Enrollment.
2. Enrollment → mengikuti → ModulePresentation.
3. ModulePresentation → menyediakan → LearningResource.
4. ModulePresentation → memiliki → Assessment.
5. Enrollment → mengakses → LearningResource.
6. Enrollment → mengumpulkan → Assessment.

Tambahkan reverse untuk setiap relasi, sehingga konfigurasi awal memiliki **5 tipe node dan 12 tipe edge terarah**. Edge akses hanya dibuat dari aktivitas paling lambat `t`; edge pengumpulan hanya dari submit eligible paling lambat `t`. Reverse membawa informasi waktu yang sama dengan edge asal.

Kehadiran Resource/Assessment juga dibatasi waktu. Pada konfigurasi konservatif, masukkan resource yang sudah teramati sampai cutoff dan asesmen yang sudah memiliki submit eligible atau tenggat teramati sampai cutoff. Metadata tenggat/bobot diperlakukan sebagai jadwal yang diketahui saat asesmen tersedia; tulis asumsi ini dan uji penghilangan metadata jadwal bila waktu publikasinya tidak dapat dipastikan. Katalog masa depan tidak ditambahkan dari keseluruhan periode.

```mermaid
flowchart LR
    S[Student] -->|memiliki| E[Enrollment: target]
    E -->|mengikuti| M[ModulePresentation]
    M -->|menyediakan| R[LearningResource]
    M -->|memiliki| A[Assessment]
    E -->|akses sampai t| R
    E -->|submit sampai t| A
```

Diagram menampilkan relasi maju; implementasi juga memiliki reverse. Node `Region`, `EducationLevel`, dan `IMDBand` dari diskusi awal disimpan sebagai opsi eksperimen tambahan. Jika ketiganya ditambahkan dengan relasi Enrollment–kategori dan reverse, total menjadi 8 tipe node dan 18 tipe edge terarah. Hasilnya harus dibedakan dari konfigurasi inti.

### 7.2 Proyeksi fitur dan message passing

| Tipe               | `in_dim` awal                                                  | `out_dim` |
| ------------------ | -------------------------------------------------------------- | --------- |
| Student            | `1`                                                            | `64`      |
| Enrollment         | `12 + K_age + K_region + K_education`                          | `64`      |
| ModulePresentation | `1 + K_module + K_season`                                      | `64`      |
| LearningResource   | `K_activity + 4`: dua atribut minggu dan dua indikator missing | `64`      |
| Assessment         | `K_assessment_type + 4`: tenggat, bobot, dua indikator missing | `64`      |

`K_*` adalah ukuran encoding kategori train, termasuk kategori penanganan missing/unknown. Proyeksi Linear per tipe mengubah input yang berbeda ukuran menjadi embedding 64 dimensi.

Rancangan model:

- Heterogeneous GraphSAGE dengan dua layer; parameter dibedakan menurut relasi.
- Mean aggregation dalam tetangga tiap relasi dan mean antarrelasi masuk.
- `SAGEConv` dengan root term dinonaktifkan. Tambahkan satu jalur skip Linear `64 → 64` per tipe tujuan pada hasil agregasi, untuk mempertahankan fitur node sendiri tanpa mengulang root pada setiap relasi.
- Setiap layer diikuti LayerNorm, ReLU, dan dropout awal `0,3`; node tanpa pesan tetap memperoleh representasi dari jalur dirinya.
- Kepala klasifikasi MLP `64 → 32 → 2 logits` pada embedding Enrollment.

Dua layer memberi jangkauan sampai dua hop. Parameter per relasi membedakan, misalnya, pesan dari resource yang diakses dan asesmen yang dikumpulkan. Tim menguji manfaat relasi tersebut melalui ablation, yaitu eksperimen menghapus relasi tertentu dari model.

`SAGEConv` standar tidak langsung memakai `edge_attr`. Pada konfigurasi ini, hitungan klik dan recency masuk melalui fitur Enrollment. Menyimpan atribut edge tidak berarti model menggunakannya. Operator edge-aware, HGT, atau R-GCN baru diuji sebagai konfigurasi lain. [Dokumentasi SAGEConv](https://pytorch-geometric.readthedocs.io/en/latest/generated/torch_geometric.nn.conv.SAGEConv.html), [HeteroConv](https://pytorch-geometric.readthedocs.io/en/latest/generated/torch_geometric.nn.conv.HeteroConv.html).

```mermaid
flowchart TD
    D[Split data dan filter sampai cutoff] --> G[Graf per split dan cutoff]
    G --> P[Linear per tipe: d_type ke 64]
    P --> L1[Heterogeneous GraphSAGE layer 1]
    L1 --> N1[Residual, LayerNorm, ReLU, dropout]
    N1 --> L2[Heterogeneous GraphSAGE layer 2]
    L2 --> N2[Residual, LayerNorm, ReLU, dropout]
    N2 --> E[Embedding Enrollment: 64]
    E --> H[MLP: 64 ke 32 ke 2 logits]
    H --> O[Skor risiko dan kelas prediksi]
```

Kepala MLP mengubah embedding menjadi prediksi dua kelas. Loss awal adalah weighted cross-entropy; bobot kelas berasal dari train. Konfigurasi mulai yang diusulkan: Adam, learning rate `0,001`, weight decay `0,0001`, maksimum 200 epoch, dan early stopping setelah 20 epoch tanpa kenaikan AP validation. Simpan checkpoint dengan AP validation tertinggi. Gunakan seed `42`, `123`, dan `2026` untuk model yang melibatkan keacakan.

Angka tersebut merupakan titik awal, belum hasil tuning. Catat perubahan konfigurasi dan versi dependensi. Tuning memakai validation; test digunakan setelah konfigurasi dan threshold dikunci. Model terpisah per cutoff memudahkan pemeriksaan input temporal.

## 8. Evaluasi temporal

### 8.1 Pembagian data dan waktu tersedianya label

| Bagian                         | Cohort awal | Fungsi                                                                                          |
| ------------------------------ | ----------- | ----------------------------------------------------------------------------------------------- |
| Train                          | `2013B`     | Fit model, encoder, scaler, dan bobot kelas                                                     |
| Validation historis            | `2013J`     | Pilih konfigurasi, epoch, dan threshold dari data historis yang sudah selesai sebelum pengujian |
| Test temporal                  | `2014J`     | Ukur prediksi pada cohort lebih baru                                                            |
| Dikeluarkan dari protokol awal | `2014B`     | Hindari memakai outcome yang belum tentu tersedia sebelum snapshot awal test                    |

Train berisi data untuk belajar; validation untuk memilih model; test untuk mengukur hasil setelah pilihan model selesai. Pembagian di atas harus diperiksa dari metadata aktual sebelum dikunci. Label untuk fitting/tuning harus sudah tersedia sebelum waktu prediksi test pertama. Jika tanggal awal hanya diketahui sampai bulan, gunakan batas kalender konservatif dan tulis asumsi tersebut.

Validation `2013J` digunakan secara retrospektif. Rancangan ini tidak mengklaim bahwa semua outcome `2013B` sudah diketahui ketika hari ke-28 `2013J` berlangsung. Periksa pula apakah setiap modul tersedia pada cohort yang dibutuhkan. Perubahan split dilakukan sebelum melihat performa test, dengan alasan dan dampak cakupannya dicatat.

### 8.2 Kategori learning dan pemisahan mahasiswa

Skenario utama adalah **Inductive Learning**: graf pelatihan tidak berisi node enrollment test. Pisahkan `id_student` dengan urutan train, validation, test. Mahasiswa yang pernah masuk train dikeluarkan dari validation/test; mahasiswa validation dikeluarkan dari test. Laporkan jumlah enrollment yang hilang akibat aturan ini.

Bangun graf terpisah per split dan cutoff. Tidak ada edge lintas split atau embedding ID yang digunakan ulang. Saat inferensi test, hubungan antarnode dalam cohort test boleh dipakai jika informasinya sudah tersedia sampai cutoff. Label tetangga tetap ditutup. Ini menguji node baru dalam satu batch cohort; pengujian mahasiswa yang kembali dapat dibuat sebagai analisis lain.

Jika graf validation/test ikut dimasukkan saat pelatihan, laporkan eksperimen tersebut sebagai transductive dan pisahkan dari hasil utama.

### 8.3 Perbandingan yang dijalankan

Baseline awal: majority predictor, Logistic Regression, satu model gradient boosting, dan MLP tanpa adjacency. Semua menerima fitur dasar, populasi eligible, split, dan cutoff yang sama. Tambahkan ringkasan metadata yang relevan pada baseline atau jelaskan perbedaan input jika GNN memperoleh informasi tambahan.

Jalankan GNN penuh dan dua ablation: menghapus relasi akses beserta reverse; menghapus relasi submit beserta reverse. Tabel hasil harus menyatakan model, cutoff, seed, jumlah sampel, dan konfigurasi fitur/relasi. Gunakan tiga seed untuk model yang melibatkan keacakan; baseline deterministik dicatat sebagai deterministik.

| Metrik                                 | Pelaporan                                                                                                                                    |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| Average Precision (AP)                 | Metrik utama untuk merangkum kurva precision–recall; tulis prevalensi kelas risiko sebagai acuan. AP dibedakan dari luas trapezoidal PR-AUC. |
| Macro F1                               | Ringkasan dua kelas                                                                                                                          |
| Precision, Recall, dan F1 kelas risiko | Kualitas peringatan dan kasus risiko yang terlewat                                                                                           |
| ROC-AUC                                | Metrik pembanding tambahan                                                                                                                   |
| Confusion matrix                       | Jumlah benar/salah per kelas pada threshold terpilih                                                                                         |

Pilih threshold untuk memaksimalkan Macro F1 pada validation; jika seri, pilih yang memberi recall kelas risiko lebih tinggi. Catat threshold setiap model/cutoff. Laporkan tiap cutoff secara terpisah serta mean dan simpangan baku seed bila berlaku. Metrik yang memerlukan dua kelas ditandai tidak terdefinisi jika syaratnya tidak terpenuhi.

Jika menambahkan confidence interval melalui bootstrap, ambil ulang sampel pada level mahasiswa. Brier score, reliability plot, dan audit kelompok demografi dapat menjadi analisis tambahan. Hasil OULAD tidak digunakan untuk menyimpulkan efektivitas pendampingan atau akurasi pada mahasiswa UNESA.

## 9. Pemeriksaan leakage sebelum hasil dipakai

Leakage adalah masuknya informasi ke input atau proses pemilihan model yang semestinya belum tersedia ketika prediksi dibuat. Tim menyimpan hasil pemeriksaan berikut bersama notebook evaluasi.

| Pemeriksaan         | Kriteria lulus                                                                                                        |
| ------------------- | --------------------------------------------------------------------------------------------------------------------- |
| Target terpisah     | `final_result`, label turunan, dan statistik outcome tidak masuk fitur atau pesan                                     |
| Withdrawal terpisah | `date_unregistration` dan indikator missing-nya hanya untuk eligibility/audit, bukan input                            |
| Batas event         | Semua aktivitas/submit pembentuk fitur dan edge memiliki waktu `≤ t`                                                  |
| Batas node/metadata | Resource/Assessment memenuhi aturan ketersediaan; reverse tidak menambahkan informasi masa depan                      |
| Nilai asesmen       | `score` dan `is_banked` tidak masuk konfigurasi minimum                                                               |
| Transformasi        | Semua objek yang dipelajari dari data di-fit pada train; test tidak dipakai menghitung vocabulary/scaling/bobot kelas |
| Identitas           | Irisan mahasiswa antarsplit kosong; seluruh snapshot enrollment mengikuti split yang sama                             |
| Graf                | Sampler/pelatihan hanya menerima graf train; tidak ada edge lintas split                                              |
| Kematangan label    | Outcome fitting/tuning tersedia sebelum titik prediksi test pertama                                                   |
| Pemilihan model     | Hyperparameter, epoch, dan threshold dipilih dari validation; hasil test tidak menentukan perubahan model             |
| Pemisahan dataset   | Tidak ada join mahasiswa/modul antara OULAD dan kurikulum UNESA tanpa hubungan yang dapat dibuktikan                  |

Uji juga batas hari: event pada `t` masuk, event pada `t+1` keluar; withdrawal pada `t` tidak eligible. Node tanpa interaksi harus tetap dapat diproses. Mengubah label tidak boleh mengubah fitur/graf yang dibangun.

## 10. Pembagian tugas empat orang

Setiap orang menulis langsung bagian proposal yang ditanggungnya. Nama/NIM dan penetapan ketua tetap diisi pada template resmi; tabel kerja ini memakai nomor orang.

| Penanggung jawab | Bagian template                                                                                                                                     | Pekerjaan dan serah-terima                                                                                                                                                  |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Orang 1          | Informasi Umum Proyek: identitas/URL GitHub, Judul, Permasalahan Graf, Revisi?, Pertanyaan penelitian, Deskripsi Rumusan masalah, Tujuan, Referensi | Menulis narasi SIKAT/VINESA, pertanyaan dan tujuan; memilih 4–5 jurnal sesuai ketentuan; memeriksa riwayat kompetisi; menyatukan proposal dan memeriksa isian administratif |
| Orang 2          | Informasi Detil Dataset Tabular/Graf: Sumber dataset, Deskripsi awal fitur, Aspek khusus                                                            | Menghasilkan manifest OULAD, data dictionary dan EDA aktual; mengerjakan dataset kurikulum UNESA secara terpisah; menyerahkan kunci join dan aturan kualitas ke Orang 3     |
| Orang 3          | Ontologi/Topologi: Jenis simpul/busur, Fitur simpul, Jumlah Fitur, Ilustrasi; Desain dan Alasan pra-proses                                          | Menghasilkan snapshot, fitur, graf, diagram ontologi dan dimensi aktual; menyerahkan tensor serta manifest split/cutoff ke Orang 4                                          |
| Orang 4          | Rencana Metode: Desain/Alasan MESSAGE, Lapisan/Alasan GNN, Desain/Alasan post-proses, Ilustrasi arsitektur; Langkah Pengerjaan                      | Menghasilkan arsitektur, baseline, pelatihan, hasil metrik/ablation dan narasi inductive; memeriksa protokol waktu bersama Orang 3                                          |

Orang 2–3 menyamakan definisi tabel, join, dan fitur tersedia. Orang 3–4 menyamakan dimensi, arah edge, cutoff, serta input yang benar-benar dipakai operator. Orang 1 memeriksa agar narasi tujuan dan kesimpulan sesuai eksperimen. Semua anggota tergabung di repositori dan menyimpan bukti kontribusi nyata.

## 11. Milestone resmi dan kriteria penerimaan

### 11.1 Jadwal dari naskah UAS

| Tahap         | Mode     | Pengumpulan             | Revisi                  |
| ------------- | -------- | ----------------------- | ----------------------- |
| Proposal      | Luring   | **2–3 Desember 2026**   | **9–10 Desember 2026**  |
| Kemajuan      | Asinkron | **9–10 Desember 2026**  | **16–17 Desember 2026** |
| Laporan Akhir | Luring   | **16–17 Desember 2026** | Tidak dicantumkan       |

Sumber: [UAS] Table 1, hlm. 1. Tahun mengikuti semester pada naskah. Jam, sesi kelas, dan URL pengumpulan mengikuti Google Classroom. Tidak ada deadline internal tambahan yang ditetapkan dalam overview ini. Persetujuan judul tetap mendahului pengerjaan proyek sesuai R05.

### 11.2 Checklist proposal

- [ ] Kelas, identitas/NIM, judul, URL GitHub, dan status revisi terisi.
- [ ] Satu pertanyaan terbuka, objectives, target Enrollment, dan definisi `Fail/Withdrawn` konsisten.
- [ ] Empat–lima jurnal internasional tahun ≥2020, penerbit selain MDPI, disertai judul, DOI, dan uraian relevansinya.
- [ ] Sumber, proses akuisisi, atribut/deskripsi/tipe data, serta aspek khusus dataset terisi sesuai template.
- [ ] Ukuran EDA berasal dari perhitungan. Yang belum dihitung ditandai belum tersedia dan ditindaklanjuti; jangan mengisi angka perkiraan sebagai hasil.
- [ ] Jenis/jumlah node dan edge, fitur/dimensi, gambar ontologi, dan gambar arsitektur tersedia.
- [ ] Pra-proses, MESSAGE, operator/layer/skip, post-proses, alasan desain, langkah latih, metrik, dan kategori learning terisi.
- [ ] Pemeriksaan ketentuan topik kompetisi dicatat; ambiguitas dibawa ke paparan proposal.
- [ ] Proposal dipaparkan sesuai jadwal; status persetujuan judul dicatat.

### 11.3 Checklist kemajuan

- [ ] Laporan sesuai template dan tautan GitHub dikumpulkan melalui Google Classroom pada rentang resmi.
- [ ] Seluruh anggota tergabung; source code dalam notebook, README, dan visualisasi mentah tersedia.
- [ ] Status E01–E13 didukung artefak yang sudah ada; pekerjaan belum selesai beserta kendalanya ditulis.
- [ ] Waktu commit terakhir pada `main` dan bukti pengumpulan disimpan.

### 11.4 Checklist eksperimen dan laporan akhir

- [ ] E01–E09 menghasilkan artefak yang dapat diperiksa; semua kegagalan audit yang memengaruhi hasil diselesaikan.
- [ ] Model dinilai pada sampel test yang sama, dengan tiga cutoff, konfigurasi, seed, dan ukuran sampel yang jelas.
- [ ] Anggota lain berhasil menjalankan ulang notebook sesuai README; catat keterbatasan reproduksi bila ada.
- [ ] Status dataset kurikulum UNESA ditulis sesuai bukti E10, termasuk kegagalan/ketidaklengkapan jika terjadi.
- [ ] Masukan proposal/kemajuan ditangani sesuai rentang revisi resmi.
- [ ] Presentasi hasil, soft copy, hardcopy laporan akhir, dan formulir penggunaan Generative/Agentic AI tersedia sesuai ketentuan.
- [ ] Laporan mengikuti template akhir yang telah diperiksa tim; seluruh klaim hasil didukung eksperimen yang benar-benar dijalankan.

Checkbox di atas masih kosong. Penyusunan overview tidak menyatakan pekerjaan tersebut telah lulus.

## 12. Struktur berkas dan urutan kerja

Struktur berikut merupakan usulan pengorganisasian. Persyaratan resmi tetap notebook, README, dan visualisasi mentah pada repositori.

```text
EduGuard/
  README.md
  requirements.txt
  notebooks/
    01_oulad_acquisition_eda.ipynb
    02_temporal_features_graph.ipynb
    03_baselines_gnn.ipynb
    04_evaluation_leakage_audit.ipynb
    05_unesa_curriculum.ipynb
  data/
    manifests/
    processed/oulad/
    processed/unesa_curriculum/
  configs/
  docs/
    proposal/
    progress/
    final/
    data_dictionary/
  outputs/
    exploration/
    figures/
    predictions/
    metrics/
```

README menjelaskan sumber/versi data, cara memperoleh data besar, urutan notebook, dependensi, konfigurasi, serta status pekerjaan. Data mentah besar tidak perlu dipaksakan masuk GitHub; sediakan petunjuk akuisisi dan checksum.

Urutan setelah persetujuan judul: E01–E02 → E03 → E04–E05 → E06–E07 → E08–E09 → pelaporan hasil. Persiapan literatur dan proposal mengikuti tahap proposal. Jalur kurikulum UNESA dapat berjalan terpisah dari eksperimen OULAD setelah ruang lingkupnya ditetapkan.

## 13. Referensi dan tautan kerja

### 13.1 Kandidat jurnal untuk proposal

Daftar ini merupakan bahan awal. Tim tetap perlu membaca paper dan menulis gap penelitian. Empat kandidat berikut memenuhi kategori tahun/penerbit; paper OULAD 2017 menjadi atribusi tambahan.

| Judul dan publikasi                                                                                                                                                                     | DOI                                                                          | Pemakaian awal                                              |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------- |
| Wu et al. _A Comprehensive Survey on Graph Neural Networks_. IEEE Transactions on Neural Networks and Learning Systems, 32(1), 4–24, 2021; online 2020. IEEE.                           | [10.1109/TNNLS.2020.2978386](https://doi.org/10.1109/TNNLS.2020.2978386)     | Dasar desain dan evaluasi GNN                               |
| Zhou et al. _Graph neural networks: A review of methods and applications_. AI Open, 1, 57–81, tahun volume 2020; daring 2021. Elsevier/KeAi.                                            | [10.1016/j.aiopen.2021.01.001](https://doi.org/10.1016/j.aiopen.2021.01.001) | Komponen model dan message passing                          |
| Khosravi et al. _Explainable Artificial Intelligence in education_. Computers and Education: Artificial Intelligence, 3, 100074, 2022. Elsevier.                                        | [10.1016/j.caeai.2022.100074](https://doi.org/10.1016/j.caeai.2022.100074)   | Penjelasan prediksi dalam konteks pendidikan                |
| Azizi et al. _Visibility graph analysis for educational data: potentials and a case study of predicting at-risk online students_. Scientific Reports, 15, 32036, 2025. Springer Nature. | [10.1038/s41598-025-17760-1](https://doi.org/10.1038/s41598-025-17760-1)     | Penelitian graf pada pendidikan/OULAD dengan metode berbeda |

Metadata dapat ditelusuri pada [IEEE](https://xplorestaging.ieee.org/document/9046288/media), [AI Open](https://www.sciencedirect.com/science/article/pii/S2666651021000012), serta tautan DOI di tabel. Angka performa paper lain tidak langsung dibandingkan jika label, split, dan cutoff berbeda.

Sumber dataset: Kuzilek, Hlosta, dan Zdrahal, _Open University Learning Analytics dataset_, Scientific Data, 2017. [DOI 10.1038/sdata.2017.171](https://doi.org/10.1038/sdata.2017.171). Paper ini tidak memenuhi batas tahun referensi wajib, tetapi perlu dicantumkan untuk atribusi OULAD. Berita institusi, dokumentasi perangkat lunak, dan paper konferensi juga tidak menggantikan empat–lima jurnal wajib.

### 13.2 Template dan formulir resmi

Tautan berikut diekstrak dari PDF UAS:

- [Template proposal](https://docs.google.com/document/d/1zf5kuzavc8mPy3I9FKzVp66BXAMQcxgG/edit?usp=sharing&ouid=110489118676252437379&rtpof=true&sd=true).
- [Template kemajuan](https://docs.google.com/document/d/1R60coQmKBlVpGDuuDcZMPw2Fyu7fD4bj/edit?usp=sharing&ouid=110489118676252437379&rtpof=true&sd=true).
- [Template laporan akhir](https://docs.google.com/document/d/15HkHUeWlNdCbGYW5T-LW7xvYLG3fv26T/edit?usp=sharing&ouid=110489118676252437379&rtpof=true&sd=true).
- [Formulir penggunaan Generative/Agentic AI](https://docs.google.com/document/d/1opciHqDc_nzCCbMPh2E1ODdE-3J7L6Uaz_kN_CKsDpc/edit?tab=t.0).

Isi daring template kemajuan, laporan akhir, dan formulir AI belum diperiksa dalam penyusunan overview. Tim harus membukanya sebelum tahap terkait. Tautan pengumpulan mengikuti Google Classroom.

## 14. Informasi yang masih harus diisi tim

| Informasi                                                       | Tindakan berikutnya                                                   |
| --------------------------------------------------------------- | --------------------------------------------------------------------- |
| Kelas, identitas/NIM, ketua, URL GitHub                         | Isi di proposal resmi                                                 |
| Persetujuan judul dan ketentuan topik kompetisi                 | Catat keputusan dosen serta hasil pemeriksaan                         |
| Alasan pemilihan OULAD                                          | Dokumentasikan penelusuran data Indonesia dan kecocokan topiknya      |
| Statistik data, cakupan cohort, dimensi fitur, jumlah node/edge | Lengkapi dari akuisisi dan EDA aktual sebelum rancangan akhir dikunci |
| Hasil scraping, performa model, serta bukti pengumpulan         | Tambahkan hanya setelah pekerjaan dilakukan dan diperiksa             |
| Jam/sesi/URL pengumpulan dan pembaruan instruksi dosen          | Cocokkan dengan pengumuman Google Classroom                           |
