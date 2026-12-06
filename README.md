# EduGuard | Deteksi dini risiko gagal atau mengundurkan diri dari mata kuliah

UAS Graf Sains Data, S1 Sains Data, FMIPA, Universitas Negeri Surabaya  
Semester Gasal 2026/2027 · [Repository Github EduGuard](https://github.com/AlFirdaus008/gsd-uas-2026)

EduGuard memakai tujuh tabel OULAD (_Open University Learning Analytics Dataset_) untuk memprediksi risiko gagal atau mengundurkan diri dari mata kuliah. Tim akan membandingkan tiga arsitektur jaringan saraf graf (GNN) heterogen dengan empat model pembanding. Prediksi dibuat saat perkuliahan mencapai 10%, 20%, dan 30% dari durasi tiap penyelenggaraan.

**Tahap saat ini.** Tim memilih Edge Classification sebagai tugas utama. Penerimaan kategori tersebut untuk UAS menunggu konfirmasi Pak Ibnu. Data OULAD dan notebook eksplorasi awal sudah tersedia. Proposal sudah ditelaah. Sebelum melatih model, tim akan memeriksa waktu ketersediaan data dan menetapkan protokol eksperimen.

[Ketentuan UAS](#3-ketentuan-resmi-uas) · [Data dan fitur](#5-data-oulad-dan-pengolahannya) · [Desain graf dan GNN](#7-desain-graf-dan-gnn) · [Evaluasi](#8-evaluasi-temporal-dan-protokol-eksperimen) · [Pembagian tugas](#10-pembagian-tugas-empat-orang) · [Jadwal](#11-jadwal-dan-kriteria-penerimaan)

## 1. Tujuan dan ruang lingkup

### 1.1 Satu prediksi per pendaftaran mata kuliah

Di OULAD, satu penyelenggaraan (_presentation_) adalah satu modul yang dibuka pada satu periode. Setiap mahasiswa yang terdaftar pada penyelenggaraan itu memiliki satu busur `Enrollment` dari `Mahasiswa` ke `PenyelenggaraanMataKuliah`, dengan kunci `(id_student, code_module, code_presentation)`. Jika seorang mahasiswa mengambil dua modul, model memberi dua skor risiko, masing-masing untuk pendaftaran yang masih aktif pada hari prediksi.

Judul pada proposal saat ini tercantum di bawah ini.

> EduGuard: Deteksi Dini Risiko Kegagalan Akademik Mahasiswa Menggunakan Heterogeneous Graph Neural Network sebagai Prototipe Pendukung Early Warning System UNESA.

Kelas risiko mencakup `Fail` dan `Withdrawn`. OULAD mencatat hasil pendaftaran pada modul tersebut. Status `Withdrawn` sendiri tidak menjelaskan alasan mahasiswa mengundurkan diri, kemampuannya, atau status studinya di universitas.

| Komponen               | Rancangan penelitian                                                                                                                                                            |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Keluaran utama         | Notebook, data olahan, graf, konfigurasi, prediksi, visualisasi, dan laporan UAS                                                                                                |
| Tugas utama            | Edge Classification. Model mengklasifikasikan risiko setiap busur `Enrollment` yang aktif saat cutoff                                                                        |
| Label biner            | Kelas 1 mencakup `Fail` dan `Withdrawn`. Kelas 0 mencakup `Pass` dan `Distinction`                                                                                              |
| Label asli             | Simpan `final_result` empat kelas dan encoding empat kelas secara terpisah dari input                                                                                           |
| Tugas tambahan         | Edge Regression untuk skor asesmen mendatang. Jika jadwal dan label mendukung, bandingkan klasifikasi saja (_single-task_) dengan klasifikasi dan regresi bersama (_multitask_) |
| Ontologi inti          | 12 tipe simpul dan 13 relasi maju (R1–R13). Dengan arah balik, ada 26 tipe busur terarah                                                                                        |
| Cutoff utama           | `t = floor(p × module_presentation_length)`, `p ∈ {0.10, 0.20, 0.30}`                                                                                                           |
| Cutoff pada EDA lama   | Hari 28/56/84 hanya untuk EDA lama                                                                                                                                              |
| Arsitektur             | A memakai Heterogeneous Graph Transformer (HGT). B memakai HeteroConv dengan operator per relasi. C memakai HeteroConv di lapisan pertama lalu HGT                              |
| Kedalaman dan operator | 1–4 lapisan menghasilkan 11 susunan arsitektur unik. O0–O7 mengatur operator pada blok HeteroConv                                                                               |
| Ketersediaan nilai     | Analisis utama memakai aturan _strict temporal_. Pengujian _score-aware_ memakai asumsi waktu rilis yang ditetapkan sebelum eksperimen                                          |
| Data                   | OULAD untuk pengembangan, pelatihan, dan evaluasi prototipe UAS                                                                                                                 |
| Pemilihan model        | Pilih model menurut Average Precision (AP) pada data validasi. Buka data uji setelah model dan ambang keputusan ditetapkan                                                      |
| Dashboard              | Opsional setelah keluaran penelitian selesai                                                                                                                                    |

### 1.2 Pertanyaan dan tujuan penelitian

Kolom pertanyaan penelitian pada template memuat satu pertanyaan payung.

> Seberapa baik GNN heterogen mendeteksi risiko gagal atau mengundurkan diri dari mata kuliah dibandingkan model tabular ketika keduanya menggunakan data yang tersedia pada awal perkuliahan?

Tim menjawab pertanyaan tersebut melalui empat subpertanyaan berikut.

| ID  | Subpertanyaan                                                                  | Bukti yang direncanakan                                                                                               |
| --- | ------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------- |
| RQ1 | Seberapa baik GNN mendeteksi kelas risiko dibandingkan model tabular?          | Bandingkan AP GNN dengan kelas mayoritas, Logistic Regression, XGBoost, dan MLP pada pendaftaran dan cutoff yang sama |
| RQ2 | Bagaimana pilihan operator per relasi memengaruhi prediksi?                    | Bandingkan O0–O7 dan kendalikan atribut busur yang dapat dibaca setiap operator                                       |
| RQ3 | Bagaimana jumlah dan susunan lapisan memengaruhi prediksi?                     | Bandingkan A1–A4, B1–B4, dan C2–C4                                                                                    |
| RQ4 | Apakah tugas tambahan memprediksi skor asesmen memperbaiki klasifikasi risiko? | Bandingkan klasifikasi saja dengan model dua tugas pada masukan dan sampel klasifikasi yang sama                      |

Untuk setiap perbandingan, tim mencatat hipotesis, perubahan konfigurasi, hasil validasi, dan kesalahan prediksi. Jika model tabular mengungguli GNN, hasil itu tetap menjawab RQ1.

### 1.3 Keluaran penelitian

| Keluaran          | Isi yang harus tersedia                                                                                   |
| ----------------- | --------------------------------------------------------------------------------------------------------- |
| Data olahan OULAD | Kunci enrollment, eligibility, cutoff persen dan hari aktual, fitur, mask, label terpisah, manifest split |
| Graf              | Kamus 12 tipe simpul dan 13 relasi beserta arah balik, diagram, serta jumlah aktual per split dan cutoff  |
| Eksperimen        | Baseline dan kandidat GNN, konfigurasi A/B/C dan O0–O7, seed, checkpoint, log dan biaya komputasi         |
| Prediksi          | Kunci enrollment, waktu as-of, cutoff, model, seed, skor risiko, threshold, prediksi dan label evaluasi   |
| Evaluasi          | AP, metrik pendukung, confusion matrix, ukuran sampel, ablation, audit leakage, keterbatasan temporal     |
| Dokumen UAS       | Proposal, kemajuan, laporan akhir, presentasi, README, formulir penggunaan AI                             |

Laporkan keluaran model sebagai skor risiko. Gunakan istilah _probabilitas terkalibrasi_ hanya setelah menguji kalibrasinya.

## 2. Hubungan dengan SIKAT, VINESA, dan UNESA

Berita resmi UNESA pada 14 Juli 2026 melaporkan peluncuran Sistem Informasi Kinerja Akademik Terintegrasi (SIKAT) pada 13 Juli 2026. SIKAT memiliki fungsi early warning untuk membantu mengenali hambatan studi dan mendukung intervensi.

VINESA adalah LMS UNESA. Layanan e-learning kampus mendukung pengelolaan materi, evaluasi, dan komunikasi. Kegiatan ini menjadi konteks lokal untuk penelitian aktivitas belajar.

Seluruh hasil UAS akan dilaporkan sebagai hasil pada OULAD. SIKAT dan VINESA menjelaskan kebutuhan di UNESA. Penggunaan data akademik kampus dapat dibahas setelah prototipe siap dan tim memperoleh akses yang sesuai.

## 3. Ketentuan UAS

Ketentuan dan jadwal di README ini mengikuti naskah UAS Graf Sains Data dan template proposal mata kuliah. Tim memilih Edge Classification pada busur pendaftaran yang sudah diketahui. R09 masih perlu dikonfirmasi kepada Pak Ibnu karena template menyebut Node Prediction, Node Regression, dan Link Prediction.

### 3.1 Ketentuan umum, tahapan, dan dataset

| ID  | Ketentuan resmi                                                                                                                                                          |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| R01 | Mata kuliah Graf Sains Data, 3 SKS; UAS berupa proyek tim pada minggu ke-13–16 semester Gasal 2026/2027.                                                                 |
| R02 | Kelompok beranggotakan 4–5 orang. Bentuk tim 5 orang jika tersisa jumlah ganjil.                                                                                         |
| R03 | Tautan pengumpulan tahapan ujian disediakan melalui Google Classroom; pada naskah disebut menyusul.                                                                      |
| R04 | Seluruh tim wajib mengisi formulir pernyataan penggunaan Generative/Agentic AI dan mengunggahnya bersama laporan akhir.                                                  |
| R05 | Tim menulis dan memaparkan usulan judul. Judul harus disetujui sebelum proses pengerjaan proyek.                                                                         |
| R06 | Tim melaporkan progres mingguan. Naskah juga menetapkan satu tahapan pelaporan kemajuan formal melalui Google Classroom.                                                 |
| R07 | Pada seminar hasil, tim mempresentasikan pekerjaan, mengunggah soft copy, dan menyerahkan hardcopy laporan akhir kepada dosen.                                           |
| R08 | Tim menentukan masalah dan dataset tabular/graf yang akan dimodelkan menjadi graf pengetahuan.                                                                           |
| R09 | Jenis masalah dipilih sesuai template: Node Prediction, Node Regression, atau Link Prediction.                                                                           |
| R10 | Dataset topik tersedia melalui repositori publik atau sumber primer; contoh: SNAP, konect, dan Kaggle.                                                                   |
| R11 | Topik/judul proyek belum pernah dipakai pada kontes/kompetisi Pembelajaran Mesin, Data Mining, atau sejenisnya, baik secara tulisan maupun karya.                        |
| R12 | Tema Sport Science atau Kependidikan Dasar/Menengah/Tinggi mendapat nilai plus.                                                                                          |
| R13 | Tim wajib membuat laman proyek di GitHub dan memasukkan tautannya pada pengumpulan kemajuan.                                                                             |
| R14 | Setiap anggota wajib tergabung dalam repositori proyek.                                                                                                                  |
| R15 | Repositori sekurang-kurangnya memuat seluruh source code yang digunakan dalam Jupyter Notebook.                                                                          |
| R16 | Repositori memuat dokumentasi singkat proyek dalam `README.md`.                                                                                                          |
| R17 | Repositori memuat visualisasi mentah dalam notebook atau folder output yang memperlihatkan tahapan eksplorasi/corat-coret pengerjaan.                                    |
| R18 | Ketepatan waktu progres dinilai dari waktu commit terakhir pada branch `main`.                                                                                           |
| R19 | Tim yang menyusun dataset sendiri melalui scraping, cleaning, dan archiving mendapat nilai tambahan.                                                                     |
| R20 | Jika dataset sesuai ruang lingkup Indonesia tidak ditemukan, tim boleh memakai dataset bertopik sama dari negara lain.                                                   |
| R21 | Pilihan sumber dataset: Kaggle, Zenodo, HuggingFace, Dataverse, IEEE DataPort, dan Google Dataset Search. Naskah/template juga menyebut SNAP, konect, dan sumber primer. |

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

Pada kolom alasan desain post-proses, jelaskan bagaimana model menggabungkan vektor kedua simpul dan fitur busur pendaftaran menjadi dua skor kelas. Sertakan gambar ontologi dan arsitektur dalam proposal.

### 3.3 Aspek penilaian resmi

Penilaian mencakup kedalaman materi, kejelasan akuisisi dan pengolahan data, ketelitian desain GNN, kualitas visualisasi dan narasi, ketepatan waktu, serta kontribusi dataset baru. Bobot tiap aspek tidak dirinci.

Tim memilih sendiri target evaluasi, arsitektur, dan jumlah lapisan. Dashboard bersifat opsional.

## 4. Pekerjaan tim dan bukti penyelesaian

Gunakan kolom bukti saat menilai kemajuan. Misalnya, E01 selesai setelah tim dapat membaca ketujuh tabel dan mencocokkan catatan sumber, checksum, serta jumlah barisnya. Manifest adalah berkas pencatatan yang menyimpan sumber, aturan, atau daftar sampel untuk satu tahap kerja.

| ID  | Pekerjaan                 | Bukti penyelesaian                                                                                                                                                                                           | Penanggung jawab               |
| --- | ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------ |
| E01 | Akuisisi OULAD            | Tujuh tabel dapat dibaca. Manifest mencatat URL, waktu unduh, lisensi, checksum (sidik berkas), dan jumlah baris                                                                                             | Orang 2                        |
| E02 | Pemeriksaan data          | Kamus data dan pemeriksaan kunci penggabungan tersedia. Notebook menampilkan jumlah data kosong, distribusi label, rasio kelas, kelangkaan interaksi, dan pencilan                                           | Orang 2                        |
| E03 | Target dan pembagian data | Manifest mengaitkan label busur dengan kunci pendaftaran aktif, waktu prediksi, periode usulan dan periode akhir. Audit mencatat waktu ketersediaan label dan memastikan tidak ada mahasiswa pada dua split | Orang 3 dan 4                  |
| E04 | Fitur temporal            | Untuk setiap cutoff 10/20/30%, manifest mencatat hari aktual, fitur aktif, dan mask. Parameter transformasi hanya dipelajari dari data latih                                                                 | Orang 3                        |
| E05 | Graf                      | Kamus mencakup 12 tipe simpul, 13 relasi maju, dan 13 balik. Jumlah aktual per tipe tercatat untuk setiap split, penyelenggaraan, dan cutoff                                                                 | Orang 3                        |
| E06 | Baseline                  | Majority, Logistic Regression, XGBoost dan MLP menghasilkan prediksi pada sampel uji sebanding                                                                                                               | Orang 4                        |
| E07 | Perbandingan GNN          | Konfigurasi, seed, checkpoint, dan log menunjukkan arsitektur A/B/C, kedalaman 1–4, serta operator O0–O7 yang diuji. Laporan menyebut kombinasi yang dilewati beserta alasannya                              | Orang 4                        |
| E08 | Evaluasi                  | Hasil per cutoff mencakup AP, metrik pendukung, matriks kebingungan, rata-rata dan simpangan baku tiga seed, pengujian atribut, dan ablation. Sertakan hasil regresi jika dijalankan                         | Orang 4                        |
| E09 | Audit kebocoran           | Hasil pemeriksaan bagian 9 tersedia. Setiap kegagalan disertai perbaikan atau batas kesimpulan yang terdampak                                                                                                | Orang 3 dan 4                  |
| E11 | Proposal                  | Seluruh kolom template terisi, termasuk 4–5 jurnal yang memenuhi syarat. Jenis tugas, diagram graf, label, dan keluaran model konsisten dengan Edge Classification pada busur `Enrollment`, dengan konfirmasi R09                     | Semua, dikoordinasikan Orang 1 |
| E12 | Reproduksi                | Anggota lain menjalankan ulang notebook dengan data, konfigurasi, lingkungan, dan manifest yang terdokumentasi. Selisih hasil berada dalam toleransi yang dilaporkan                                         | Semua                          |
| E13 | Penyerahan                | Simpan bukti pengumpulan, commit pada `main`, presentasi, laporan, dan formulir AI sesuai tahap UAS                                                                                                          | Semua, dikoordinasikan Orang 1 |

E10 adalah nomor lama untuk scraping kurikulum UNESA. Tim menunda pekerjaan itu agar dapat menyelesaikan sistem dengan OULAD. R19 tetap tercantum sebagai peluang nilai tambahan.

Urutan eksperimen dimulai dari perbandingan awal Logistic Regression dan satu GNN pada cutoff 20%, dilanjutkan dengan perbandingan A/B/C untuk klasifikasi busur, lalu pengujian operator dan komponen graf. Regresi, kalibrasi, dashboard, dan operator lain seperti R-GCN dapat menyusul sesuai hasil audit dan anggaran. Catat hipotesis sebelum memperluas eksperimen.

## 5. Data OULAD dan pengolahannya

### 5.1 OULAD dan kunci penggabungan

OULAD memuat data anonim dari The Open University pada 2013–2014. Presentation `B` dimulai pada Februari dan `J` pada Oktober. Data tersedia dalam tujuh tabel CSV dengan lisensi CC BY 4.0. Angka 32.593 baris `studentInfo` perlu dibedakan dari jumlah mahasiswa unik; keduanya dihitung ulang saat akuisisi.

| Tabel                 | Atribut awal dan tipe pembacaan                                                                                                                                                                                                    | Pemakaian                     |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------- |
| `studentInfo`         | `id_student`: ID; `code_module`, `code_presentation`: kategori; `gender`, `region`, `highest_education`, `imd_band`, `age_band`, `disability`: kategori; `num_of_prev_attempts`, `studied_credits`: numerik; `final_result`: label | Profil enrollment dan outcome |
| `studentRegistration` | Tiga kunci enrollment; `date_registration`, `date_unregistration`: hari relatif, nullable                                                                                                                                          | Registrasi dan eligibility    |
| `courses`             | Dua kunci presentation; `module_presentation_length`: numerik                                                                                                                                                                      | Penyelenggaraan modul         |
| `vle`                 | Dua kunci presentation; `id_site`: ID; `activity_type`: kategori; `week_from`, `week_to`: numerik nullable                                                                                                                         | Resource                      |
| `studentVle`          | Tiga kunci enrollment; `id_site`: ID; `date`: hari relatif; `sum_click`: numerik                                                                                                                                                   | Aktivitas harian              |
| `assessments`         | Dua kunci presentation; `id_assessment`: ID; `assessment_type`: kategori; `date`: tenggat nullable; `weight`: numerik                                                                                                              | Metadata asesmen              |
| `studentAssessment`   | `id_assessment`, `id_student`: ID; `date_submitted`: hari relatif; `is_banked`: biner; `score`: numerik nullable                                                                                                                   | Pengumpulan dan nilai         |

Cocokkan tipe kolom dengan header dan isi CSV saat akuisisi. Kolom ID menghubungkan tabel dan tidak masuk ke model sebagai besaran numerik.

Gunakan kunci enrollment `(id_student, code_module, code_presentation)` dan kunci presentation `(code_module, code_presentation)`. Hubungkan `studentAssessment` ke metadata `assessments` dahulu untuk mengetahui presentation yang tepat. Periksa pasangan `id_site` dan presentation saat menghubungkan resource. Join hanya berdasarkan `id_student` dapat menggandakan atau mencampur record antar-enrollment.

### 5.2 Pemeriksaan awal data

Notebook EDA harus melaporkan jumlah mahasiswa unik, enrollment, presentation, resource, asesmen, dan interaksi sebelum/sesudah filter. Periksa keunikan kunci, duplikasi, record tanpa pasangan, serta jumlah baris sebelum/sesudah join.

Hitung jumlah nilai kosong per kolom dan jumlah pendaftaran per kelas. Periksa sebaran klik, hari aktif, derajat simpul, dan pencilan. Pertahankan pencilan yang sesuai dengan catatan sumber. Dokumentasikan setiap koreksi atau penghapusan.

Untuk mengukur kelangkaan interaksi R5 (_sparsity_), hitung pasangan pendaftaran–sumber belajar dalam penyelenggaraan yang sama.

`sparsity (%) = 100 × (1 − jumlah pasangan unik teramati / jumlah pasangan yang mungkin)`

Penyebut mencakup pasangan antara pendaftaran aktif dan sumber belajar yang tersedia pada hari prediksi. Catat aturan ketersediaan sumber belajar dan hitung per split serta cutoff. Untuk ketimpangan kelas, laporkan jumlah kelas risiko dan nonrisiko beserta rasio mayoritas/minoritas. Jika penyebut nol, tandai ukuran tersebut sebagai tidak terdefinisi. Persentase fitur tabular bernilai nol dilaporkan terpisah dari _sparsity_ R5.

### 5.3 Hari prediksi dan informasi yang tersedia

Untuk setiap penyelenggaraan `o`, baca durasi `L_o = module_presentation_length` dari `courses`. Hari prediksi (_cutoff_) adalah `t_o(p) = floor(p × L_o)` untuk `p` sebesar 10%, 20%, atau 30%. Hari mulai perkuliahan bernomor 0. Kejadian pada `t_o` masih masuk, sedangkan kejadian pada `t_o + 1` sudah di luar batas. Catat persentase, durasi, dan hari aktual dalam manifest. Angka hari 28/56/84 hanya berlaku untuk EDA lama.

Masukkan busur `Enrollment` sebagai target jika mahasiswa sudah terdaftar (`date_registration ≤ t_o`) dan masih aktif (`date_unregistration` kosong atau `> t_o`). Sisihkan pendaftaran tanpa tanggal registrasi dan laporkan jumlah yang tidak bisa ditentukan statusnya. Tanggal pengunduran diri hanya dipakai untuk menentukan keaktifan dan untuk audit. Keluarkan tanggal, indikator kosong, serta turunannya dari fitur model. Gunakan pembagian mahasiswa yang sama pada ketiga cutoff, lalu tentukan kembali pendaftaran yang aktif pada masing-masing hari.

Untuk klik, gunakan `studentVle.date ≤ t_o` dengan jendela aktivitas di bagian 5.5. Untuk pengumpulan tugas, gunakan `date_submitted ≤ t_o` dan `is_banked = 0`. Catatan _banked_ menandai nilai yang dibawa dari periode lain. Pisahkan dari hitungan pengumpulan dan R6, lalu laporkan jumlahnya. Periksa nilai klik negatif, tanggal janggal, dan baris tanpa pasangan sebelum agregasi.

OULAD mencatat kapan mahasiswa mengumpulkan tugas (`date_submitted`). Kolom itu tidak menunjukkan kapan nilai diumumkan. Aturan penggunaan skor bergantung pada skenario berikut.

| Skenario                   | Input nilai                                                                                                                                                               | Status klaim                                                                                             |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| Strict temporal (utama)    | Keluarkan skor yang waktu rilisnya tidak diketahui beserta statistik, urutan, dan mask yang diturunkan dari skor tersebut                                                 | Periksa ketersediaan metadata dan label secara terpisah                                                  |
| Score-aware (sensitivitas) | Contoh asumsi: nilai tersedia `δ` hari setelah pengumpulan. Tetapkan `δ` sebelum eksperimen dan gunakan skor hanya jika waktu tersebut sudah lewat atau tepat pada cutoff | Laporkan asumsi dan hasil untuk beberapa jeda jika layak. Tanggal rilis sebenarnya tetap tidak diketahui |

Dalam analisis utama, keluarkan seluruh komponen berbasis skor atau isi slotnya dengan nol dan gunakan penanda nonaktif yang sama untuk semua pendaftaran. Pola skor kosong atau terisi pada berkas akhir juga mengandung informasi setelah cutoff. Model masih dapat memakai riwayat pengumpulan yang sudah terjadi.

Masukkan sumber belajar yang sudah terlihat melalui aktivitas sampai waktu prediksi (_as-of_). Masukkan asesmen yang sudah terlihat melalui pengumpulan yang sah, atau melalui jadwal yang diasumsikan sudah tersedia. Pengamatan mahasiswa lain hanya boleh berasal dari split dan waktu yang diizinkan. `week_from` dan `week_to` memuat rencana penggunaan sumber belajar. Keduanya tidak menetapkan tanggal publikasi. Jika tim memakai tenggat dan bobot tanpa bukti waktu publikasi, nyatakan asumsi jadwal dan ulangi pengujian tanpa metadata itu. Katalog satu periode penuh dapat memuat item yang baru muncul sesudah cutoff.

### 5.4 Label dan pemisahan input

| `final_result` | `result_4class` (encoding dokumentasi) | `risk_label` |
| -------------- | -------------------------------------- | ------------ |
| Distinction    | 0                                      | 0            |
| Pass           | 1                                      | 0            |
| Fail           | 2                                      | 1            |
| Withdrawn      | 3                                      | 1            |

Simpan `final_result`, `result_4class`, dan `risk_label` di tabel label berkunci pendaftaran. Cocokkan `risk_label` dengan indeks busur `Enrollment` saat menghitung loss atau metrik. Pisahkan label dari fitur simpul, atribut busur, dan pesan antarsimpul. Label empat kelas tetap tersedia untuk audit.

### 5.5 Fitur busur pendaftaran dan interaksi

#### Fitur busur `Enrollment`

Usulan awal memuat 19 komponen. Tabel ini menetapkan urutan dasar sebelum penambahan fitur lama, penanda data kosong (_mask_), atau profil.

| Kelompok      | Fitur (urutan tetap)                                                                                                                                                      | Definisi                                                                                                                                 |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Riwayat (3)   | `studied_credits`, `num_of_prev_attempts`, `registration_day`                                                                                                             | Kredit yang sedang dipelajari, percobaan sebelumnya pada modul, tanggal registrasi relatif. Bukan nilai outcome dari offering lain       |
| Nilai (10)    | `mean_score`, `weighted_score`, `min_score`, `max_score`, `last_score`, `std_score`, `score_change`, `failed_assessment_count`, `observed_score_count`, `weight_coverage` | Hanya dari skor yang tersedia menurut skenario; simpangan baku populasi; perubahan = terakhir − pertama; skor <40 dihitung gagal asesmen |
| Aktivitas (6) | `total_clicks`, `active_days`, `unique_resources`, `avg_daily_clicks`, `last_activity_day`, `inactivity_days`                                                             | Ringkasan seluruh resource pada enrollment hingga as-of                                                                                  |

Hitung aktivitas pada hari `[0,t_o]`. `avg_daily_clicks = total_clicks/(t_o+1)`. `active_days` menghitung hari unik dengan klik positif, meski mahasiswa membuka beberapa sumber pada hari yang sama. `last_activity_day` adalah hari terakhir dengan klik positif dan `inactivity_days = t_o − last_activity_day`. Simpan aktivitas sebelum hari 0 untuk audit. Jika aktivitas itu diuji, catat jendela dan penyebut baru. `log1p(total_clicks)` tetap tersedia sebagai pilihan transformasi.

Pertahankan lima fitur tambahan dari rancangan lama: `submitted_assessment_count`, `late_submission_ratio`, `no_submission`, `late_ratio_undefined`, dan `no_activity`. Hitung rasio terlambat hanya untuk pengumpulan yang tenggatnya diketahui. Jika penyebut nol, isi rasio dengan nol dan aktifkan `late_ratio_undefined`. Jika belum ada aktivitas, isi hari terakhir dan jarak waktunya dengan nilai netral serta aktifkan `no_activity`.

Simpan urutan mask per eksperimen. Mask yang mungkin diperlukan mencakup data registrasi atau fitur sumber yang kosong, `no_observed_score`, `score_change_undefined` (kurang dari dua skor), dan `weight_coverage_undefined`. Pisahkan skor nol yang teramati dari nilai yang belum tersedia.

Dalam skenario _strict temporal_, nonaktifkan sepuluh komponen nilai beserta turunannya jika waktu rilis tidak diketahui. Simpan daftar fitur aktif, mask, aturan imputasi, dan lebar masukan aktual (`d_E`) sebelum dimasukkan ke decoder.

#### R5 · Akses sumber belajar

Untuk setiap pasangan `(enrollment_key, resource_key)`, simpan lima fitur dalam urutan `[total_clicks, active_days, first_access_day, last_access_day, recency]`. Bentuk busur dari interaksi yang sudah teramati. Akses pertama dan terakhir mengacu pada hari dengan klik positif, dan `recency = t_o − last_access_day`. Gunakan `id_site` bersama kunci penyelenggaraan. Periksa baris nol dan duplikat sebelum menghitung fitur.

#### R6 · Pengumpulan asesmen

Setiap pengumpulan yang sah sampai cutoff memiliki empat slot dasar `[score, date_submitted, submission_delay, score_available]`. Hitung `submission_delay = date_submitted − due_date`. Nilai negatif berarti tugas dikumpulkan lebih awal. Jika tenggat kosong, gunakan nilai netral dan mask tambahan `due_date_missing`.

Pada analisis utama, keluarkan kedua slot terkait skor atau tetapkan `score = 0` dan `score_available = 0` untuk semua busur. Pada analisis sensitivitas, aktifkan `score_available` hanya jika skor memenuhi asumsi waktu rilis. Simpan data mentah lengkap di luar masukan encoder.

Relasi lain dapat memakai struktur tanpa atribut numerik. Operator memerlukan konteks penyelenggaraan untuk menyaring R8–R10. Untuk busur balik, salin atribut dan mask dari pasangan asal. Arah balik memiliki parameter sendiri. Tanda `recency` dan `submission_delay` tetap mengikuti definisi waktunya.

### 5.6 Skor mentah, urutan, bobot, dan coverage

Simpan skor mentah bersama kunci asesmen, bobot, tenggat, tanggal pengumpulan, asumsi waktu rilis, dan mask. Urutkan skor yang tersedia menurut `(due_date, id_assessment)`. Letakkan tenggat kosong di akhir dan tandai. Gunakan urutan ini untuk `last_score` dan `score_change`. Jika ingin menguji urutan berdasarkan tanggal pengumpulan, catat sebagai varian terpisah.

Untuk satu pendaftaran, ambil kelompok asesmen acuan `A_o`. Gunakan `O_o(t)` untuk menyatakan bagian dari kelompok itu yang skornya tersedia bagi pendaftaran tersebut pada waktu `t`. Dengan bobot `w_i` dan skor `s_i`, hitung

`weighted_score(t) = Σ[i∈O_o(t)] w_i s_i / Σ[i∈O_o(t)] w_i`

`weight_coverage(t) = Σ[i∈O_o(t)] w_i / Σ[i∈A_o] w_i`

`weighted_score` merangkum nilai yang sudah teramati. Nilai akhir resmi mata kuliah tidak dapat diturunkan dari rata-rata ini. Sertakan skor nol yang teramati dan biarkan skor mendatang kosong. Jika jumlah bobot pada penyebut nol, tandai hasil sebagai tidak terdefinisi. Asesmen berbobot nol tetap dapat masuk ke statistik tak tertimbang seperti rata-rata biasa, minimum, maksimum, simpangan baku, dan jumlah skor.

Hitung kelompok TMA/CMA terpisah dari Exam. OULAD umumnya memberi bobot Exam tersendiri dan sering tidak memuat skornya. Menjumlahkan bobot tugas 100% dan Exam 100% akan mencampur dua dasar penilaian. Gunakan total bobot rencana sebagai penyebut `weight_coverage` hanya jika jadwal itu diasumsikan sudah diketahui saat prediksi. Jika hanya katalog teramati yang tersedia, beri nama berbeda untuk cakupan terhadap katalog tersebut atau nonaktifkan fiturnya.

Simpan tiga bentuk nilai secara terpisah: skor mentah, urutan skor dengan padding dan mask, serta statistik busur pendaftaran. Penggunaan urutan sebagai fitur model masih opsional. Tentukan panjang padding dan kosakata dari data latih atau jadwal yang sah, lalu catat cara menangani urutan yang lebih panjang. Dalam analisis utama, nonaktifkan urutan dan mask yang bergantung pada nilai akhir berkas.

### 5.7 Encoding, profil, dan reproduksi fitur

Gunakan data latih untuk menetapkan imputasi, skala, kosakata kategori, dan bobot kelas. Pisahkan kategori kosong (_missing_) dari kategori yang baru muncul di luar data latih (_unknown_). Catat `K_*` (lebar pengodean kategori), urutan kategori, satuan, mask, transformasi, serta `in_dim/out_dim`. Ambil `region`, `imd_band`, `highest_education`, dan `age_band` dari pendaftaran yang sedang diprediksi. Simpan `gender` dan `disability` untuk audit atau eksperimen opsional sesuai izin. IMDBand mengikuti sumber OULAD. Penerapannya sebagai ukuran sosial-ekonomi di Indonesia memerlukan dasar tersendiri. Cara menjaga konteks profil saat pertukaran pesan ada di bagian 7.1.

## 6. Alur prototipe OULAD

1. **Tentukan pendaftaran aktif.** Untuk satu penyelenggaraan mata kuliah, hitung hari prediksi dari durasinya. Pilih mahasiswa yang sudah terdaftar dan masih aktif pada hari tersebut (bagian 5.3).
2. **Bangun graf sampai hari prediksi.** Hubungkan pendaftaran dengan aktivitas belajar dan pengumpulan asesmen yang sudah terjadi. Gunakan konteks profil pada pendaftaran itu. Simpan `final_result` terpisah untuk pelatihan dan evaluasi (bagian 7).
3. **Hasilkan satu skor risiko per pendaftaran.** Bandingkan model pada pembagian mahasiswa dan cutoff yang sama. Pilih model dan ambang keputusan dari data validasi. Catat kunci pendaftaran, hari prediksi, skor, dan kelas hasil prediksi (bagian 8).

Jika data UNESA tersedia dan prototipe siap, tim dapat mencocokkan kunci pendaftaran, definisi hasil studi, serta waktu pencatatan aktivitas dan nilai dengan data kampus. Akurasi pada mahasiswa UNESA perlu diuji menggunakan data kampus yang berizin.

## 7. Desain graf dan GNN

Gunakan kamus ini untuk membangun graf pada E04–E07. Catat jumlah simpul dan busur aktual per split dan cutoff, termasuk tipe dengan nol anggota. Untuk setiap eksperimen penghapusan komponen (_ablation_), catat kembali tipe dan fitur yang tersisa.

### 7.1 Kamus node, kunci, dan konteks profil

| Tipe node                 | Kunci                                             | Fitur input awal dan dimensi sebelum proyeksi                                                                                                    |
| ------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Mahasiswa                 | `id_student`                                      | Konstanta `1` (`d=1`); tanpa embedding ID terlatih. Profil yang berubah tidak disatukan ke node ini                                              |
| MataKuliah                | `code_module`                                     | One-hot kode kategori modul (`K_module`, termasuk unknown); bukan angka kontinu atau outcome modul                                               |
| PenyelenggaraanMataKuliah | `(code_module, code_presentation)`                | `module_presentation_length` (`d=1`); konteks modul/periode melalui R2/R7                                                                        |
| PeriodeAkademik           | `code_presentation`                               | Tahun numerik dan musim B/J (`d=1+K_season`); tanpa embedding periode unik terlatih                                                              |
| SumberBelajar             | `(code_module, code_presentation, id_site)`       | `week_from`, `week_to` dan dua mask missing (`d=4`); jenis melalui R12; metadata hanya bila sah pada as-of                                       |
| Asesmen                   | `(code_module, code_presentation, id_assessment)` | Due date, weight dan dua mask missing (`d=4`); jenis melalui R11; bukan skor target                                                              |
| Wilayah                   | Nilai kategori `region` yang dinormalisasi        | One-hot `K_region`                                                                                                                               |
| IMDBand                   | Nilai kategori `imd_band`                         | One-hot `K_imd`; missing bukan kategori deprivasi nyata                                                                                          |
| TingkatPendidikan         | Nilai kategori `highest_education`                | One-hot `K_education`                                                                                                                            |
| JenisAsesmen              | `assessment_type`                                 | One-hot `K_assessment_type` (TMA/CMA/Exam sesuai data)                                                                                           |
| JenisSumberBelajar        | `activity_type`                                   | One-hot `K_activity`                                                                                                                             |
| BidangKeilmuan            | Label bidang dari sumber pemetaan modul           | One-hot `K_field`. Gunakan `unknown` untuk modul yang bidangnya belum terverifikasi                                                              |

Proyeksikan fitur tiap tipe dengan Linear/MLP `d_type → 64`. Pelajari pengodean kategori dari data latih saja. Simpan slot khusus untuk _missing_ dan _unknown_. Kategori yang baru terlihat di data uji masuk ke _unknown_. Jika metadata dinonaktifkan, catat apakah model mengisi slot dengan konstanta atau memakai satu fitur konstan bernilai `1`.

Tujuh CSV OULAD tidak memuat kolom `BidangKeilmuan`. Untuk R13, buat tabel `code_module → bidang` hanya jika dokumentasi atau publikasi OULAD mendukung pemetaan itu. Simpan URL, versi, alasan pemetaan, dan status verifikasinya. Gunakan `unknown` jika bukti belum tersedia. Selama semua modul masih `unknown`, kontribusi R13 sebagai informasi bidang belum dapat dinilai. Kode modul anonim tidak memberi dasar untuk mencocokkannya dengan mata kuliah UNESA.

Wilayah, IMDBand, dan TingkatPendidikan masuk melalui R8–R10. Jika diuji, `age_band` menjadi fitur tambahan pada busur `Enrollment` (`+K_age` di luar 19 dimensi). `gender` dan `disability` hanya tersedia untuk audit atau varian terpisah sesuai izin. Ketiganya tidak menambah tipe simpul. Jika kategori profil juga masuk langsung ke fitur busur pendaftaran, catat salinan itu agar pengujian tanpa profil dapat menghapusnya.

Setiap busur profil R8–R10 menyimpan `(id_student, code_module, code_presentation, category)`. Gunakan modul dan periode untuk menyaring profil saat membangun snapshot. Arahkan profil kosong ke kategori khusus _missing_ atau gunakan mask. Periksa duplikasi sebelum menggabungkan busur.

Seorang mahasiswa dapat memiliki catatan profil berbeda di dua penyelenggaraan. Jika keduanya terhubung ke simpul `Mahasiswa` yang sama, GNN dapat mencampur kedua profil meskipun setiap busur sudah diberi kode penyelenggaraan. Untuk rancangan awal, bangun subgraf untuk penyelenggaraan dan hari prediksi target. Ambil profil dari pendaftaran itu. Jika memakai satu graf untuk beberapa penyelenggaraan, saring pesan atau pisahkan representasinya agar profil lain tidak ikut. Penambahan riwayat lintas penyelenggaraan memerlukan audit waktu dan pengujian tersendiri.

### 7.2 Relasi graf dan arah balik

R1 adalah busur Enrollment dari mahasiswa ke penyelenggaraan mata kuliah, dengan kunci pendaftaran dan fitur pada bagian 5.5. Kode pada tabel ini mengidentifikasi relasi graf, sedangkan kode pada bagian ketentuan UAS mengidentifikasi persyaratan tugas.

| ID  | Arah maju                                   | Nama relasi                    | Kunci / atribut                                    |
| --- | ------------------------------------------- | ------------------------------ | -------------------------------------------------- |
| R1  | Mahasiswa → PenyelenggaraanMataKuliah | terdaftar | Kunci pendaftaran; atribut dan label terpisah |
| R2  | MataKuliah → PenyelenggaraanMataKuliah      | diselenggarakan_sebagai        | Offering key; struktural                           |
| R3  | PenyelenggaraanMataKuliah → SumberBelajar   | menyediakan                    | Offering + site; hanya resource tersedia           |
| R4  | PenyelenggaraanMataKuliah → Asesmen         | memiliki                       | Offering + assessment; hanya asesmen tersedia      |
| R5  | Mahasiswa → SumberBelajar                   | mengakses                      | Enrollment + resource; 5 dimensi                   |
| R6  | Mahasiswa → Asesmen                         | mengumpulkan                   | Enrollment + assessment; 4 dimensi + mask tambahan |
| R7  | PenyelenggaraanMataKuliah → PeriodeAkademik | berlangsung_pada               | Offering + periode                                 |
| R8  | Mahasiswa → Wilayah                         | berdomisili_di                 | Enrollment context + kategori                      |
| R9  | Mahasiswa → IMDBand                         | memiliki_kategori_deprivasi    | Enrollment context + kategori                      |
| R10 | Mahasiswa → TingkatPendidikan               | memiliki_pendidikan_sebelumnya | Enrollment context + kategori                      |
| R11 | Asesmen → JenisAsesmen                      | berjenis                       | Assessment key + jenis                             |
| R12 | SumberBelajar → JenisSumberBelajar          | berjenis                       | Resource key + jenis                               |
| R13 | MataKuliah → BidangKeilmuan                 | termasuk_dalam                 | Modul + lookup bidang yang diverifikasi            |

Tambahkan `rev_Ri` untuk setiap relasi `Ri` dengan menukar asal dan tujuan. Skema lengkap memiliki 13 relasi maju dan 13 relasi balik. Salin waktu, konteks, atribut, dan mask ke pasangan baliknya. Gunakan parameter terpisah untuk tiap arah. Label risiko hanya melekat pada busur pendaftaran sebagai target.

```mermaid
flowchart LR
    M[Mahasiswa] -->|R1 Enrollment, target klasifikasi| O[PenyelenggaraanMataKuliah]
    C[MataKuliah] -->|R2 diselenggarakan sebagai| O
    O -->|R3 menyediakan| S[SumberBelajar]
    O -->|R4 memiliki| A[Asesmen]
    M -->|R5 mengakses hingga as-of| S
    M -->|R6 mengumpulkan hingga as-of| A
    O -->|R7 berlangsung pada| P[PeriodeAkademik]
    M -->|R8 profil kontekstual| W[Wilayah]
    M -->|R9 profil kontekstual| I[IMDBand]
    M -->|R10 profil kontekstual| T[TingkatPendidikan]
    A -->|R11 berjenis| JA[JenisAsesmen]
    S -->|R12 berjenis| JS[JenisSumberBelajar]
    C -->|R13 termasuk dalam| B[BidangKeilmuan]
```

Diagram menampilkan arah maju. Setiap pendaftaran aktif menjadi busur R1, termasuk tanpa klik atau pengumpulan. Dengan arah balik R5/R6, informasi interaksi mencapai Mahasiswa dalam satu lapisan dan dapat mencapai PenyelenggaraanMataKuliah melalui R1 pada lapisan berikutnya. Ringkasan interaksi R1 tetap tersedia langsung pada decoder.

### 7.3 Kandidat arsitektur dan kedalaman

| ID  | Layer 1    | Layer 2    | Layer 3    | Layer 4    |
| --- | ---------- | ---------- | ---------- | ---------- |
| A1  | HGT        | —          | —          | —          |
| A2  | HGT        | HGT        | —          | —          |
| A3  | HGT        | HGT        | HGT        | —          |
| A4  | HGT        | HGT        | HGT        | HGT        |
| B1  | HeteroConv | —          | —          | —          |
| B2  | HeteroConv | HeteroConv | —          | —          |
| B3  | HeteroConv | HeteroConv | HeteroConv | —          |
| B4  | HeteroConv | HeteroConv | HeteroConv | HeteroConv |
| C2  | HeteroConv | HGT        | —          | —          |
| C3  | HeteroConv | HGT        | HGT        | —          |
| C4  | HeteroConv | HGT        | HGT        | HGT        |

Ada 11 konfigurasi unik: empat HGT (A), empat HeteroConv dengan operator per relasi (B), dan tiga gabungan (C). Pada satu lapisan, C1 identik dengan B1. Susunan lain, seperti HGT diikuti HeteroConv, hanya diuji jika ada hipotesis yang ingin dijawab. Tim memilih arsitektur dari hasil validasi.

### 7.4 Operator per relasi (O0–O7)

O0 adalah konfigurasi awal untuk blok HeteroConv. Tabel berikut berlaku untuk busur maju dan balik dengan parameter terpisah. Kelompok struktur dan profil berisi sepuluh relasi, yaitu R2, R3, R4, dan R7–R13.

| Relasi                                         | Layer HeteroConv pertama | Layer HeteroConv berikutnya (hingga 4) |
| ---------------------------------------------- | ------------------------ | -------------------------------------- |
| R1 dan rev_R1                                  | TransformerConv          | TransformerConv                        |
| R5 dan rev_R5                                  | GATv2Conv                | TransformerConv                        |
| R6 dan rev_R6                                  | TransformerConv          | TransformerConv                        |
| Sepuluh relasi struktur/profil beserta reverse | GraphSAGE (`SAGEConv`)   | GraphSAGE (`SAGEConv`)                 |

Pada kandidat B, tabel berlaku di setiap lapisan. Pada C, hanya lapisan pertama yang memakai HeteroConv. Seluruh lapisan A dan lapisan berikutnya pada C memakai HGT.

| ID  | Perubahan terhadap O0 pada blok HeteroConv dan reverse                                                       | Hipotesis / tujuan                                                                   |
| --- | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| O0  | Gunakan tabel awal di atas                                                                                   | Acuan untuk menguji apakah operator yang dipilih per relasi membantu klasifikasi     |
| O1  | Semua relasi GraphSAGE                                                                                       | Apakah agregasi sederhana cukup?                                                     |
| O2  | Semua relasi TransformerConv                                                                                 | Apakah operator seragam yang mendukung edge attributes cukup?                        |
| O3  | R6 GATv2 pada semua blok HeteroConv                                                                          | Pengaruh cara memasukkan atribut asesmen ke attention/pesan                          |
| O4  | R5 TransformerConv pada semua blok HeteroConv                                                                | Pengaruh menghilangkan GATv2 awal pada R5                                            |
| O5  | R5 GATv2 pada semua blok HeteroConv                                                                          | Pengaruh mempertahankan GATv2 sepanjang kedalaman                                    |
| O6  | R1 dan arah baliknya memakai GATv2 di semua blok HeteroConv                                                  | Menguji pengaruh operator pada hubungan mahasiswa dengan penyelenggaraan mata kuliah       |
| O7  | Usulan awal memakai GATv2 di semua blok HeteroConv untuk sepuluh relasi struktur dan profil, termasuk R8–R10 | Menguji perhatian pada struktur dan profil dengan operator R1/R5/R6 tetap seperti O0 |

Cakupan O7 masih berupa usulan. Jika profil ikut diubah, hasil O7 mengukur perubahan gabungan pada struktur dan profil. Untuk memisahkan pengaruhnya, O7a dapat mengubah tujuh relasi nonprofil saja (R2/R3/R4/R7/R11/R12/R13). Catat pilihan dan hipotesis sebelum eksperimen.

Jalankan satu kali setiap konfigurasi yang identik pada kondisi dan seed yang sama. Misalnya, O0 dan O5 menghasilkan susunan yang sama pada B1 dan pada tiap kandidat C karena R5 hanya melewati satu blok HeteroConv. Kesamaan operator pada satu relasi saja belum membuat dua model identik. Hitung jumlah eksperimen operator setelah keluarga dan kedalaman model dipilih.

GraphSAGE menguji apakah rata-rata pesan tetangga sudah cukup. Pada GATv2, atribut busur dapat memengaruhi bobot perhatian. Bila sebuah simpul hanya memiliki satu tetangga untuk suatu relasi, bobot softmax menjadi satu dan perubahan atribut pada jalur perhatian saja tidak mengubah pesan. Pada TransformerConv, atribut juga dapat masuk ke _key_ dan _value_, sehingga dapat mengubah isi pesan. Perbedaan inilah yang diuji lewat O0–O7.

### 7.5 Proyeksi, MESSAGE, agregasi, dan update

Linear/MLP memetakan fitur setiap tipe simpul ke 64 dimensi. Pada HeteroConv, operator relasi membentuk pesan `m_(u→v,r) = φ_r(h_u,h_v,e_uv)` jika mendukung atribut `e_uv`. Operator lainnya memakai fitur simpul dan struktur. GraphSAGE merata-ratakan pesan tetangga dalam satu relasi. GATv2 dan TransformerConv memakai bobot perhatian. Untuk menggabungkan keluaran dari beberapa relasi, usulan awal menetapkan `HeteroConv(aggr='mean')` secara eksplisit.

Usulan pembaruan untuk HeteroConv adalah `h_v_next = Dropout(ReLU(LayerNorm(skip_v(h_v) + mean_r(m_vr))))`. Gunakan satu jalur _skip_ `64→64` per tipe tujuan agar simpul tanpa pesan tetap membawa representasinya sendiri. Jika memakai jalur eksternal ini, nonaktifkan kontribusi _root_ internal pada SAGE/Transformer dan hindari residual ganda pada GATv2. Untuk relasi bipartit, tetapkan `add_self_loops=False` pada GATv2. HGT memiliki perhatian per tipe dan _skip_ internal. Saat implementasi, catat perbedaan normalisasi dan residual antararsitektur.

Untuk operator berbasis perhatian, usulan awal memakai empat _head_, masing-masing 16 dimensi, lalu menggabungkannya menjadi 64. Opsi merata-ratakan empat head yang masing-masing berdimensi 64 memiliki jumlah parameter berbeda. Catat jumlah head, cara penggabungan, dropout, jumlah parameter, dan waktu proses. Jika hipotesis membutuhkannya, tim dapat menguji dimensi 32/128, satu atau dua head, agregasi mean/sum, ReLU/GELU, LayerNorm/BatchNorm, penggunaan skip, dropout, atau laju belajar.

### 7.6 Kontrol edge attributes antararsitektur

Pada PyG standar, HGTConv menggunakan `x_dict` dan `edge_index_dict`. HGTConv dan SAGEConv tidak membaca langsung vektor numerik `edge_attr`. GATv2Conv dan TransformerConv dapat membacanya melalui `edge_dim`. Periksa argumen yang diteruskan ke setiap operator. Semua kandidat mendapat fitur busur Enrollment yang sama pada decoder, tanpa memasukkannya ke encoder pada perbandingan awal.

| Kondisi kontrol              | Aturan                                                                                                                                          | Interpretasi                                                                                  |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Encoder tanpa atribut busur  | Samakan fitur simpul, struktur graf, dan kepala klasifikasi untuk A/B/C. Nonaktifkan atribut numerik R1, R5 dan R6                                  | Membandingkan arsitektur pada informasi yang sama                                             |
| Encoder dengan atribut busur | Serahkan atribut R1, R5 dan R6 pada operator yang mendukungnya dengan aturan waktu yang sama                                                        | Mengukur kinerja konfigurasi lengkap. Selisih hasil dapat berasal dari akses terhadap atribut |
| Penghapusan fitur            | Uji terpisah penghapusan atribut R5/R6, ringkasan interaksi pada busur pendaftaran, dan keduanya sekaligus. Sertakan mask dan fitur turunannya | Memisahkan kontribusi atribut busur dari ringkasan pada busur target                         |

Untuk relasi O2/O7 yang tidak memiliki atribut numerik, jalankan operator tanpa `edge_dim` atau catat konstanta yang dipakai. Jika tim memodifikasi HGT atau SAGE agar membaca atribut, beri nama varian itu dan uji dengan kontrol yang sama. Samakan anggaran pencarian, split, seed, fitur yang tersedia, decoder, loss, dan aturan pemilihan. Laporkan jumlah parameter dan waktu proses setiap model meskipun dimensi tersembunyinya sama-sama 64.

### 7.7 Klasifikasi busur pendaftaran dan pelatihan awal

Encoder menghasilkan vektor 64 dimensi untuk Mahasiswa dan PenyelenggaraanMataKuliah. Untuk setiap busur Enrollment aktif, gabungkan kedua vektor dengan fitur busur berdimensi d_E. Decoder MLP `(128 + d_E) → 64 → 32 → 2` menghasilkan dua logit. Hitung weighted cross-entropy hanya pada busur R1 aktif berlabel pada graf latih. Gunakan skor kelas risiko untuk AP dan ambang dari validasi. Busur balik R1 tidak menjadi sampel klasifikasi kedua. Struktur R1 dan arah balik boleh hadir sebagai informasi pendaftaran yang sudah diketahui; label dan informasi setelah cutoff tidak boleh masuk encoder.

```mermaid
flowchart TD
    D[Data dan manifest split/as-of] --> G[Graf kontekstual pada cutoff]
    G --> P[Proyeksi fitur simpul ke 64]
    P --> A[HGT 1-4 lapisan]
    P --> B[HeteroConv 1-4 lapisan]
    P --> C[HeteroConv lalu HGT 2-4 lapisan]
    A --> Z[Vektor Mahasiswa dan Penyelenggaraan, masing-masing 64]
    B --> Z
    C --> Z
    G --> E[Fitur busur Enrollment berdimensi d_E]
    Z --> H[MLP 128+d_E ke 64 ke 32 ke 2]
    E --> H
    H --> O[Skor risiko per busur Enrollment]
```
Usulan awal memakai _weighted cross-entropy_ dengan bobot kelas dari data latih, Adam dengan laju belajar `0.001`, _weight decay_ `0.0001`, dan dropout `0.3`. Latih model terpisah per cutoff dengan seed 42, 123, dan 2026. Batasi pelatihan hingga 200 epoch, hentikan setelah 20 epoch tanpa perbaikan AP validasi, dan simpan checkpoint dengan AP validasi tertinggi. Angka ini masih dapat berubah saat tim menetapkan protokol.

Pilih _full-batch_ atau _neighbor sampling_ setelah mengukur ukuran graf dan memori. Jika memakai sampling, mulai dari kedua simpul ujung busur Enrollment yang menjadi target, lalu ambil tetangganya dari graf pada split dan cutoff yang sama. Catat jumlah tetangga per relasi dan lapisan. Pendaftaran tanpa interaksi tetap mendapat prediksi.

### 7.8 Edge Regression tambahan dan multitask

Regresi opsional memprediksi skor 0–100 untuk asesmen mendatang. Sebelum melihat data setelah cutoff, tentukan horizon dan bentuk pasangan `(enrollment_key, assessment_key)` dari jadwal yang tersedia saat itu. Contohnya adalah asesmen berikutnya menurut tenggat yang sudah diketahui. Jika definisi asesmen mendatang mensyaratkan tugas yang belum dikumpulkan, periksa status pengumpulan hanya sampai cutoff. Siapa yang kelak mengumpulkan tugas atau mendapat skor tidak boleh memengaruhi daftar kandidat. Simpan pasangan prediksi terpisah dari R6, yang hanya mencatat pengumpulan yang sudah terjadi. Jika waktu publikasi jadwal belum diketahui, uji sebagai skenario dengan asumsi jadwal tersedia atau tunda regresi.

Bekukan daftar kandidat dan fitur lebih dahulu. Saat menghitung loss atau mengevaluasi hasil, cocokkan skor yang kemudian teramati dengan daftar tersebut. Hitung loss regresi hanya untuk target berskor. Mahasiswa yang tidak mengumpulkan tetap masuk hitungan kandidat dengan target tidak teramati. Laporkan jumlah kandidat, jumlah yang memiliki skor, dan proporsinya. Galat yang dihasilkan hanya menggambarkan kelompok dengan skor teramati. Keluarkan nilai, tanggal pengumpulan, keterlambatan, indikator pengumpulan mendatang, serta turunannya dari masukan. Mask target regresi hanya berlaku untuk loss dan evaluasi. Pertahankan sampel serta fitur klasifikasi yang sama saat membandingkan _single-task_ dengan _multitask_.

Head regresi menggabungkan vektor mahasiswa, vektor penyelenggaraan, vektor asesmen, fitur busur pendaftaran, dan fitur pasangan yang sudah diketahui pada cutoff. MLP menghasilkan satu angka. Tetapkan lebar masukan setelah daftar fitur pasangan selesai. Pada model _multitask_, satu encoder memasok dua head terpisah. Usulan loss adalah `L = L_CE + λ L_Huber`, dengan skor dinormalisasi ke 0–1. Uji `λ = 0, 0.1, 0.5, 1.0`. Nilai `λ = 0` menjadi pembanding klasifikasi saja. Hitung MAE dan RMSE setelah prediksi dikembalikan ke skala 0–100, serta laporkan R². Nilai manfaat tugas tambahan dari perubahan AP, Macro F1, dan recall klasifikasi, disertai galat regresi.

## 8. Evaluasi temporal dan protokol eksperimen

Pembagian data dan urutan eksperimen di bawah ini merupakan usulan. Saat riset dimulai, tim akan memeriksa kalender OULAD dan mencatat keputusan akhir sebelum membuka data uji.

### 8.1 Usulan pembagian periode dan ketersediaan label

| Bagian                 | Periode usulan | Penggunaan                                                                          |
| ---------------------- | -------------- | ----------------------------------------------------------------------------------- |
| Latih                  | `2013B`        | Pelajari parameter model dan transformasi data, serta hitung bobot kelas            |
| Validasi historis      | `2013J`        | Pilih model, checkpoint, dan ambang keputusan secara retrospektif                   |
| Uji                    | `2014J`        | Evaluasi periode lebih baru setelah seluruh pilihan dikunci                         |
| Di luar pembagian awal | `2014B`        | Hasil akhir periode ini belum tentu tersedia sebelum prediksi pertama pada data uji |

Untuk setiap penyelenggaraan, catat awal dan akhir perkuliahan, durasi, tanggal prediksi, modul yang tercakup, serta perkiraan atau batas waktu pengumuman `final_result`. Akhir perkuliahan dan tanggal pengumuman dapat berbeda. Jika hanya bulan yang diketahui, gunakan batas konservatif dan nyatakan ketidakpastiannya. Untuk mengklaim prediksi kronologis pada data uji, tim harus bisa menunjukkan bahwa semua label untuk pelatihan dan pemilihan model sudah tersedia sebelum prediksi uji pertama.

Periksa khususnya tumpang tindih 2013B dan 2013J. Jika sebuah label 2013B baru tersedia setelah hari prediksi 2013J, validasi yang melatih model dengan label itu hanya memberi perbandingan retrospektif. Mengeluarkan 2014B tidak menyelesaikan tumpang tindih ini. Untuk evaluasi kronologis, tim dapat menyaring label yang sudah tersedia pada setiap tanggal prediksi, menggeser pembagian periode (_rolling split_), atau memilih periode lain. Jika waktu label tetap belum pasti, nyatakan batas klaimnya. Putuskan berdasarkan kalender dan cakupan modul sebelum melihat skor uji.

### 8.2 As-of lintas offering dan graf terpisah

Pada dua penyelenggaraan dengan durasi berbeda, cutoff 20% dapat jatuh pada tanggal berbeda. Hitung tanggal prediksi target `o` sebagai `T_o(p) = start_o + floor(p L_o)`. Kejadian dari penyelenggaraan `q` hanya boleh masuk jika `start_q + event_day ≤ T_o(p)`. Aturan ini juga berlaku bagi registrasi, profil, katalog, dan riwayat lintas penyelenggaraan. Kejadian yang lolos batas 20% di `q` masih bisa terlalu baru bagi target `o`.

Mulai dengan satu snapshot per penyelenggaraan target dan cutoff, tanpa riwayat lintas penyelenggaraan. Jika beberapa penyelenggaraan berbagi graf, saring data dan pesan sampai tanggal prediksi setiap target. Jika tanggal mulai persis tidak tersedia, gunakan batas konservatif atau pertahankan pemisahan per penyelenggaraan. Saat membaca hasil antarcutoff, bandingkan proporsi durasi serta laporkan hari aktual dan asesmen yang sudah tersedia.

Skenario utama menguji mahasiswa yang belum pernah dilihat model saat pelatihan. Alokasikan `id_student` dengan prioritas latih → validasi → uji. Mahasiswa yang masuk data latih tidak muncul di validasi atau uji. Mahasiswa yang masuk validasi tidak muncul di uji. Gunakan alokasi yang sama pada semua cutoff. Laporkan jumlah mahasiswa dan pendaftaran yang tersisih beserta distribusi modul dan kelas sesudah penyaringan.

Bangun graf terpisah untuk data latih, validasi, dan uji pada setiap cutoff dan konteks waktu. Salin simpul kategori ke masing-masing graf dengan ID lokal. Yang ditransfer adalah parameter model dan transformasi hasil pelatihan. Cegah busur lintas split dan penggunaan kembali embedding ID mahasiswa. Gradien hanya berasal dari data latih.

Saat inferensi, model boleh memakai hubungan antaranggota kelompok uji yang sudah diketahui pada waktu prediksi dengan label tertutup. Laporkan kondisi ini sebagai evaluasi induktif pada mahasiswa baru dengan inferensi kelompok. Hasilnya belum mengukur inferensi satu mahasiswa yang terisolasi. Jika graf validasi atau uji ikut digunakan saat melatih model, laporkan eksperimen itu terpisah sebagai transduktif.

### 8.3 Tahapan eksperimen yang diusulkan

| Tahap | Kegiatan                                                                       | Kontrol / keluaran                                                                                                                                 |
| ----- | ------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0     | Audit sumber, kunci, pendaftaran aktif, waktu rilis nilai, metadata, dan label | Simpan protokol, manifest, serta keputusan yang masih terbuka sebelum pelatihan                                                                    |
| 1     | Majority, Logistic Regression, XGBoost, MLP                                    | Sampel, fitur tersedia, split, cutoff, tuning budget sebanding                                                                                     |
| 2     | A1–A4, B1–B4, C2–C4                                                            | Gunakan O0 pada B/C, dimensi 64, dan decoder yang sama. Untuk perbandingan arsitektur, gunakan kondisi encoder tanpa atribut busur pada bagian 7.6 |
| 3     | Uji O0–O7 pada keluarga dan kedalaman terpilih berdasarkan validasi            | Ubah hanya komponen yang diuji. Jalankan satu kali tiap susunan yang identik per kondisi dan seed                                                  |
| 4     | Ablation dan sensitivitas                                                      | Profil, reverse, R5/R6, atribut, uniform, nilai/jadwal, jika layak multitask                                                                       |
| 5     | Tetapkan model dan ambang dari validasi, lalu evaluasi pada data uji           | Laporkan hasil uji dengan pilihan yang sudah dikunci                                                                                               |

Tahap 2 memerlukan 11 arsitektur × 3 cutoff × 3 seed = **99 pelatihan awal** jika semua kombinasi dijalankan. Perhitungan ini belum mencakup baseline, O1–O7, kondisi atribut tambahan, tuning, ablation, sensitivitas, atau regresi. Jika anggaran terbatas, tim dapat menyaring kandidat pada cutoff 20% dengan data validasi, lalu menguji kandidat terpilih pada 10/20/30%. Catat anggaran dan kombinasi yang benar-benar dijalankan.

Untuk setiap pelatihan, simpan hipotesis, konfigurasi pembanding, komponen yang diubah dan dipertahankan, hash split, skema fitur, waktu prediksi, seed, lingkungan, perangkat keras, jumlah parameter, waktu proses, checkpoint, hasil, dan keputusan. Catat juga percobaan yang gagal. Pasangkan seed, populasi, dan cutoff antarvarian. Tiga seed mengukur variasi pelatihan pada data yang sama. Jika memakai bootstrap untuk interval, ambil sampel ulang per mahasiswa dan jelaskan ketergantungan pada periode atau modul.

### 8.4 Baseline dan ablation

Empat pembandingnya adalah prediksi kelas mayoritas dari data latih, Logistic Regression, XGBoost, dan MLP tanpa hubungan graf. Gunakan pendaftaran, cutoff, dan aturan waktu yang sama dengan GNN. Jika tetangga memberi GNN informasi tambahan, catat informasi itu dan siapkan pembanding dengan ringkasan yang setara. Untuk baseline deterministik, laporkan satu hasil tanpa memberi kesan ada variasi pelatihan antarseed.

| Ablation / perbandingan                | Apa yang diubah                                                                                                                                                                                                          |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Reverse edges                          | Hilangkan seluruh rev_R1–rev_R13; tetap dukung node tanpa incoming message                                                                                                                                               |
| Profil                                 | Hilangkan R8–R10 dan reverse/node terkait, serta salinan kategori profil pada busur pendaftaran jika ada                                                                                                                |
| R5                                     | Hilangkan akses dan reverse                                                                                                                                                                                              |
| R6                                     | Hilangkan pengumpulan dan reverse                                                                                                                                                                                        |
| R5+R6                                  | Hilangkan keduanya sebagai varian tambahan                                                                                                                                                                               |
| Jalur interaksi vs informasi interaksi | Pertahankan ringkasan pada busur pendaftaran saat menghapus R5/R6 untuk menguji jalur graf saja. Untuk menguji model tanpa informasi interaksi tersebut, hapus juga ringkasan dan fitur turunannya pada busur tersebut |
| Atribut interaksi                      | Uji penghapusan atribut busur R5/R6 dan ringkasan interaksi pada busur `Enrollment`, masing-masing lalu bersama-sama. Periksa mask dan fitur turunan                                                                   |
| Uniform operator                       | O1/O2 vs O0, pada kontrol input dan kapasitas yang dilaporkan                                                                                                                                                            |
| Nilai / metadata jadwal                | Strict vs score-aware, serta jadwal dihilangkan jika perlu                                                                                                                                                               |
| Single-task / multitask                | Populasi klasifikasi/input sama; tambahan loss regresi saja dengan query bebas future-submit                                                                                                                             |

Untuk setiap ablation, catat hipotesis, keluarga model, kedalaman, operator, jumlah tipe dan anggota yang tersisa, serta fitur yang aktif. Sebutkan apakah fitur demografi tambahan seperti usia dan gender ikut dikeluarkan ketika menghapus profil. Jika hanya satu komponen berubah, penafsiran hasilnya berlaku untuk konfigurasi pembanding tersebut.

### 8.5 Metrik, pemilihan konfigurasi, dan threshold

| Metrik                                   | Kedudukan                                                                                                                                               |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Average Precision (AP), kelas risiko     | Ukuran utama untuk memilih model pada validasi. Laporkan prevalensi kelas risiko. Gunakan definisi AP, bukan luas kurva PR dengan interpolasi trapesium |
| Recall/Precision/F1 kelas risiko         | Kasus terlewat dan ketepatan peringatan                                                                                                                 |
| Macro F1                                 | Rata-rata F1 kedua kelas. Gunakan untuk memilih ambang pada data validasi                                                                               |
| ROC-AUC, Accuracy                        | Pendukung, tidak menggantikan AP                                                                                                                        |
| Confusion matrix                         | Jumlah benar/salah pada threshold terkunci                                                                                                              |
| MAE, RMSE, R²                            | Untuk regresi. Laporkan cakupan target. Hitung galat pada skala skor 0–100. R² tidak memiliki satuan                                                    |
| Parameter, waktu train/inferensi, memori | Efisiensi; tidak dianggap identik hanya karena hidden dim 64                                                                                            |

Usulan pemilihan satu arsitektur untuk semua cutoff memakai rata-rata dari sembilan AP validasi, yaitu tiga cutoff × tiga seed (`1/9 × Σ_p Σ_s AP_val(C,p,s)`). Laporkan pula AP per cutoff dengan rata-rata dan simpangan baku antarseed. Jika tim memilih model terpisah per cutoff, tetapkan strategi itu sebelum membuka data uji. Tetapkan pula batas selisih yang dianggap kecil dan kapan efisiensi model menjadi penentu. Laporkan percobaan gagal dan AP yang tidak terdefinisi serta pengaruhnya pada perbandingan.

Pilih checkpoint berdasarkan AP validasi. Untuk mengubah skor menjadi kelas, pilih ambang (_threshold_) dengan Macro F1 validasi tertinggi. Jika seri, ambil ambang dengan recall kelas risiko lebih tinggi. Tetapkan cara memecahkan seri yang masih tersisa sebelum evaluasi. Simpan ambang per model, cutoff, dan seed, atau jelaskan cara menggabungkan prediksi validasi untuk memilih satu ambang. AP dihitung langsung dari peringkat skor. Setelah seluruh pilihan terkunci, evaluasi pada data uji. Catat sebagai keterbatasan jika hasil uji pernah dipakai kembali untuk memilih model.

Laporkan ukuran sampel, prevalensi, missingness, modul, dan eligibility setiap split/cutoff. Perubahan prevalensi karena withdrawal bukan peningkatan model dengan sendirinya. Metrik yang membutuhkan dua kelas atau variasi target ditandai tidak terdefinisi ketika syaratnya tidak terpenuhi. Kalibrasi (Brier/reliability), audit kelompok demografi, dan analisis error adalah tambahan yang relevan; prediksi tidak membuktikan sebab risiko atau efektivitas pendampingan.

## 9. Pemeriksaan leakage sebelum hasil dipakai

Kebocoran informasi (_leakage_) terjadi jika model memakai informasi yang baru diketahui setelah waktu prediksi atau jika data uji ikut menentukan model. Simpan hasil setiap pemeriksaan. Jika pemeriksaan gagal, perbaiki sumber masalah atau batasi kesimpulan yang bergantung padanya.

| Pemeriksaan        | Kriteria lulus                                                                                                                                                        |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Target pendaftaran | Setiap busur target memiliki satu label per pendaftaran; salinan balik tidak dihitung sebagai target kedua. `final_result`, `result_4class`, `risk_label`, dan turunannya hanya digunakan untuk supervisi atau evaluasi |
| Withdrawal         | Tanggal/missingness withdrawal hanya untuk eligibility dan audit; tidak ada tanggal future withdrawal di input                                                        |
| Batas event        | Aktivitas/submit pembentuk fitur dan edge tidak melewati as-of target                                                                                                 |
| Node/katalog       | Resource/asesmen/jadwal memenuhi aturan ketersediaan; tidak mengambil seluruh katalog dari masa depan                                                                 |
| Nilai              | Strict tidak memakai skor maupun statistik/availability mask aktual dari data akhir; sensitivitas ditandai asumsi                                                     |
| Banked             | Banked tidak menjadi submit/score input utama; kebijakan pengecualian dan jumlahnya tercatat                                                                          |
| Profil             | Konteks offering dipertahankan dan benar-benar difilter/masking dalam graf; tidak memakai profil terakhir global                                                      |
| Lintas offering    | Seluruh event/metadata sumber memenuhi waktu kalender prediksi offering target                                                                                        |
| Transformasi       | Imputer, scaler, vocabulary, padding policy, dan bobot kelas berasal dari train atau metadata yang sah                                                                |
| Identitas/split    | Irisan mahasiswa antarsplit kosong, snapshot konsisten, tidak ada edge lintas split                                                                                   |
| Graf/sampler       | Fitting hanya pada graf train; metadata kategori lokal tidak menghubungkan train ke test                                                                              |
| Kematangan label   | Label yang dipakai untuk melatih dan memilih model sudah tersedia pada hari prediksi uji. Catat hasil pemeriksaan tumpang tindih 2013B/2013J                          |
| Query regresi      | Kandidat berasal dari informasi saat cutoff, tanpa seleksi future submit/score; target dan turunannya tertutup                                                        |
| Pemilihan          | Arsitektur, epoch, hyperparameter dan threshold dipilih dengan validation; test tidak dipakai tuning                                                                  |
| Sumber data        | Setiap sampel, fitur, dan label pada eksperimen UAS dapat ditelusuri ke OULAD atau dokumentasi pemetaan modul OULAD                                                   |

Saat implementasi, uji perilaku graf dengan kasus berikut.

- **Batas hari.** Kejadian pada hari `t` masuk, kejadian pada `t+1` keluar, dan pendaftaran yang berakhir pada `t` sudah tidak aktif.
- **Nilai dan pengumpulan.** Skor nol dapat dibedakan dari skor kosong. Dalam skenario _strict_, perubahan skor atau mask di berkas akhir tidak mengubah masukan. Nilai _banked_ tidak membentuk busur pengumpulan baru.
- **Perubahan data.** Ganti label atau tambahkan kejadian setelah cutoff. Fitur, graf, dan daftar kandidat regresi pada cutoff semula harus tetap sama.
- **Struktur graf.** Cocokkan pasangan dan atribut busur maju dan balik. Setiap pendaftaran aktif harus menghasilkan dua skor kelas, termasuk pendaftaran tanpa interaksi.

## 10. Pembagian tugas empat orang

Setiap anggota menulis bagian proposal yang menjadi tanggung jawabnya. Tim masih perlu memasangkan nama dengan peran Orang 1–4 pada tabel kerja.

Identitas berikut mengikuti halaman pertama proposal. Periksa ejaan dan NIM sebelum pengumpulan.

| Isian     | Identitas pada proposal                      |
| --------- | -------------------------------------------- |
| Kelas     | 2024-INT                                     |
| Ketua     | Abdullah Al-Firdaus (24031554008)            |
| Anggota 1 | Syafira Najema Putri Anisa (24031554013)     |
| Anggota 2 | Rizqi Aqilah Cahayani Yuniarto (24031554087) |
| Anggota 3 | Faishal Muflih Irafanu Tsaqib (24031554170)  |

Gunakan repo resmi yang tercantum di awal README pada revisi proposal dan pengumpulan kemajuan. Pastikan keempat anggota tergabung sesuai R14.

| Penanggung jawab | Bagian template                                                                                                                                     | Pekerjaan dan serah-terima                                                                                                                                                                      |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Orang 1          | Informasi Umum Proyek: identitas/URL GitHub, Judul, Permasalahan Graf, Revisi?, Pertanyaan penelitian, Deskripsi Rumusan masalah, Tujuan, Referensi | Menulis narasi SIKAT/VINESA, pertanyaan dan tujuan; memilih 4–5 jurnal sesuai ketentuan; memeriksa riwayat kompetisi; menyatukan proposal dan memeriksa isian administratif                     |
| Orang 2          | Informasi Detil Dataset Tabular/Graf: sumber, fitur awal, dan aspek khusus OULAD                                                                    | Menyiapkan catatan sumber tujuh tabel, kamus data, dan hasil EDA. Menyerahkan kunci penggabungan serta temuan kualitas data kepada Orang 3                                                      |
| Orang 3          | Ontologi/Topologi: Jenis simpul/busur, Fitur simpul, Jumlah Fitur, Ilustrasi; Desain dan Alasan pra-proses                                          | Menghasilkan snapshot, fitur, graf, diagram ontologi dan dimensi aktual; menyerahkan tensor serta manifest split/cutoff ke Orang 4                                                              |
| Orang 4          | Rencana Metode: Desain/Alasan MESSAGE, Lapisan/Alasan GNN, Desain/Alasan post-proses, Ilustrasi arsitektur; Langkah Pengerjaan                      | Menghasilkan eksplorasi A/B/C 1–4 layer, O0–O7, kepala klasifikasi busur, baseline, pelatihan, kontrol atribut, metrik/ablation dan narasi inductive; memeriksa protokol waktu bersama Orang 3 |

Orang 2 dan 3 menyepakati kunci penggabungan serta data yang tersedia pada tiap cutoff. Orang 3 menyerahkan kamus 12 tipe simpul dan 26 tipe busur, manifest fitur dan mask untuk busur pendaftaran dan busur R5/R6, konteks profil, serta ukuran tensor. Orang 4 mencocokkannya dengan masukan operator dan menyimpan konfigurasi serta log pembanding.

Orang 3 dan 4 bersama-sama memeriksa waktu ketersediaan label, tanggal prediksi lintas penyelenggaraan, dan pembentukan kandidat regresi. Orang 1 mencantumkan Edge Classification dan meminta konfirmasi Pak Ibnu untuk R09, memasukkan satu pertanyaan payung ke template, dan mencocokkan kesimpulan dengan hasil eksperimen. Semua anggota menyimpan bukti kontribusinya.

## 11. Jadwal dan kriteria penerimaan

### 11.1 Jadwal pengumpulan dan revisi

| Tahap         | Mode     | Pengumpulan             | Revisi                  |
| ------------- | -------- | ----------------------- | ----------------------- |
| Proposal      | Luring   | **2–3 Desember 2026**   | **9–10 Desember 2026**  |
| Kemajuan      | Asinkron | **9–10 Desember 2026**  | **16–17 Desember 2026** |
| Laporan Akhir | Luring   | **16–17 Desember 2026** | Tidak dicantumkan       |

Jam, sesi kelas, dan tautan pengumpulan mengikuti pengumuman Google Classroom. Tim memerlukan persetujuan judul sebelum mulai mengerjakan proyek.

### 11.2 Checklist proposal

- [ ] Kelas, identitas/NIM, judul, URL GitHub, dan status revisi terisi.
- [ ] Pertanyaan payung dan tujuan menyebut risiko pada busur `Enrollment`. Kelas risiko mencakup `Fail` dan `Withdrawn`.
- [ ] Empat–lima jurnal internasional tahun ≥2020, penerbit selain MDPI, disertai judul, DOI, dan uraian relevansinya.
- [ ] Sumber, proses akuisisi, atribut/deskripsi/tipe data, serta aspek khusus dataset terisi sesuai template.
- [ ] Ukuran EDA berasal dari perhitungan. Yang belum dihitung ditandai belum tersedia dan ditindaklanjuti; jangan mengisi angka perkiraan sebagai hasil.
- [ ] Diagram memuat 12 tipe simpul dan 13 relasi maju beserta arah balik. Kamus fitur menjelaskan fitur busur pendaftaran, atribut R5/R6, mask, dan dimensi yang masih berupa usulan.
- [ ] Pra-proses, MESSAGE, operator/layer/skip, post-proses, alasan desain, langkah latih, metrik, dan kategori learning terisi.
- [ ] Pemeriksaan ketentuan topik kompetisi dicatat; ambiguitas dibawa ke paparan proposal.
- [ ] Kolom jenis masalah menjelaskan **Edge Classification** pada busur pendaftaran dan penerimaan R09 dikonfirmasi kepada Pak Ibnu.
- [ ] Proposal dipaparkan sesuai jadwal; status persetujuan judul dicatat.

### 11.3 Checklist kemajuan

- [ ] Laporan sesuai template dan tautan GitHub dikumpulkan melalui Google Classroom pada rentang resmi.
- [ ] Seluruh anggota tergabung; source code dalam notebook, README, dan visualisasi mentah tersedia.
- [ ] Setiap pekerjaan aktif pada bagian 4 memiliki bukti kemajuan atau catatan kendala.
- [ ] Waktu commit terakhir pada `main` dan bukti pengumpulan disimpan.

### 11.4 Checklist eksperimen dan laporan akhir

- [ ] E01–E09 menghasilkan artefak yang dapat diperiksa; semua kegagalan audit yang memengaruhi hasil diselesaikan.
- [ ] Protokol final, cakupan A/B/C/O0–O7, kontrol atribut, ablation dan status regresi sesuai run nyata; tidak ada hasil simulasi yang dilaporkan sebagai hasil.
- [ ] Label maturity, mahasiswa disjoint, konteks profil dan as-of lintas offering diaudit; keterbatasan score-aware dibedakan dari strict temporal.
- [ ] Model dinilai pada sampel test yang sama, dengan cutoff 10/20/30% dan hari aktualnya, konfigurasi, seed, serta ukuran sampel yang jelas.
- [ ] Anggota lain berhasil menjalankan ulang notebook sesuai README; catat keterbatasan reproduksi bila ada.
- [ ] Masukan proposal/kemajuan ditangani sesuai rentang revisi resmi.
- [ ] Presentasi hasil, soft copy, hardcopy laporan akhir, dan formulir penggunaan Generative/Agentic AI tersedia sesuai ketentuan.
- [ ] Laporan mengikuti template akhir yang telah diperiksa tim; seluruh klaim hasil didukung eksperimen yang benar-benar dijalankan.

## 12. Struktur berkas dan urutan kerja

Mulai dari [notebook 01 untuk akuisisi dan EDA](notebooks/01_oulad_acquisition_eda.ipynb). Notebook 02–04 adalah kerangka untuk fitur temporal, pemodelan, dan evaluasi. Proposal berada di folder [docs/proposal/](docs/proposal/).

Notebook 01 membaca tujuh CSV mentah dari folder lokal `oulad/` di akar repo. Gunakan `OULAD_DIR` jika data disimpan di lokasi lain. Folder `data/processed/oulad/` menampung hasil pengolahan. Cutoff penelitian menggunakan persentase durasi pada bagian 5.3.

```text
EduGuard/
  README.md
  requirements.txt
  oulad/                    # data mentah lokal
  notebooks/
    01_oulad_acquisition_eda.ipynb
    02_temporal_features_graph.ipynb
    03_baselines_gnn.ipynb
    04_evaluation_leakage_audit.ipynb
  data/
    manifests/
    processed/oulad/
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

Untuk data mentah yang disimpan di luar GitHub, sertakan petunjuk memperoleh versi yang sama dan checksum setiap berkas.

Setelah judul disetujui, mulai dari akuisisi dan EDA (E01–E02). Tetapkan populasi dan split (E03), lalu bentuk fitur dan graf (E04–E05). Jalankan baseline dan GNN (E06–E07), lanjutkan dengan evaluasi serta audit kebocoran (E08–E09), kemudian laporkan hasil. Persiapan proposal dan literatur mengikuti jadwal UAS.

### 12.1 Cara menjalankan ulang penelitian

Dari akar repo, pasang dependensi EDA dengan `python -m pip install -r requirements.txt`, lalu buka `python -m jupyterlab` dan jalankan notebook 01. Dependensi pelatihan akan ditambahkan ketika implementasi model tersedia.

Untuk mereproduksi seluruh eksperimen, ikuti urutan berikut.

1. Catat commit kerja, asal/versi/lisensi data, checksum setiap CSV dan arsip, waktu pengambilan, serta lokasi data mentah. Cocokkan header CSV aktual dengan dokumentasi (misalnya `module_presentation_length` vs nama `length` pada deskripsi sumber).
2. Simpan versi Python, PyTorch, PyG, pandas, scikit-learn, XGBoost, CUDA/CPU, OS dan hardware dalam requirements/lock serta environment manifest yang benar-benar diuji. Versi untuk training belum dipilih dalam revisi README ini.
3. Jalankan EDA dari kernel bersih; simpan validasi kunci, jumlah baris, missingness, label/imbalance/sparsity/outlier. Pertahankan visualisasi mentah sesuai R17. Jangan menyalin angka `OULAD.names` sebagai hasil perhitungan bila berbeda dari CSV aktual.
4. Audit waktu dan bekukan split/as-of/eligibility; simpan mapping ID lokal dan daftar sampel setiap cutoff, daftar pengecualian serta hash manifest.
5. Bangun fitur dan graf dari manifest itu dengan transformasi train saja; simpan feature schema, `d_E`, `K_*`, mask, dimensi node/edge dan kebijakan profile/jadwal/skor. Jalankan acceptance checks bagian 9.
6. Jalankan baseline, perbandingan arsitektur/operator dan ablation menurut config yang dibekukan. Simpan seed 42/123/2026, checkpoint AP validation, metrik/prediksi, runtime dan error; kunci threshold dari validation sebelum membuka test.
7. Minta anggota lain menjalankan ulang dari notebook/config yang sama, lalu bandingkan manifest, jumlah node/edge, dimensi dan keluaran prediksi/metrik. Catat toleransi numerik/nondeterminisme yang ditemukan dan bukti keberhasilan atau kendala reproduksi.

## 13. Referensi dan tautan kerja

### 13.1 Kandidat jurnal untuk proposal

Daftar ini merupakan bahan awal. Tim tetap perlu membaca paper dan menulis gap penelitian. Daftar berikut adalah rujukan tambahan. Proposal terbaru memilih lima jurnal Albreiki, Azizi, Huang, Mubarak, dan Yang; paper OULAD 2017 menjadi atribusi tambahan.

| Judul dan publikasi                                                                                                                                                                     | DOI                                                                          | Pemakaian awal                                              |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------- |
| Wu et al. _A Comprehensive Survey on Graph Neural Networks_. IEEE Transactions on Neural Networks and Learning Systems, 32(1), 4–24, 2021; online 2020. IEEE.                           | [10.1109/TNNLS.2020.2978386](https://doi.org/10.1109/TNNLS.2020.2978386)     | Dasar desain dan evaluasi GNN                               |
| Zhou et al. _Graph neural networks: A review of methods and applications_. AI Open, 1, 57–81, tahun volume 2020; daring 2021. Elsevier/KeAi.                                            | [10.1016/j.aiopen.2021.01.001](https://doi.org/10.1016/j.aiopen.2021.01.001) | Komponen model dan message passing                          |
| Khosravi et al. _Explainable Artificial Intelligence in education_. Computers and Education: Artificial Intelligence, 3, 100074, 2022. Elsevier.                                        | [10.1016/j.caeai.2022.100074](https://doi.org/10.1016/j.caeai.2022.100074)   | Penjelasan prediksi dalam konteks pendidikan                |
| Azizi et al. _Visibility graph analysis for educational data: potentials and a case study of predicting at-risk online students_. Scientific Reports, 15, 32036, 2025. Springer Nature. | [10.1038/s41598-025-17760-1](https://doi.org/10.1038/s41598-025-17760-1)     | Penelitian graf pada pendidikan/OULAD dengan metode berbeda |

Metadata dapat ditelusuri pada [IEEE](https://xplorestaging.ieee.org/document/9046288/media), [AI Open](https://www.sciencedirect.com/science/article/pii/S2666651021000012), serta tautan DOI di tabel. Angka performa paper lain tidak langsung dibandingkan jika label, split, dan cutoff berbeda.

Kuzilek, Hlosta, dan Zdrahal mendeskripsikan OULAD dalam _Open University Learning Analytics dataset_ (Scientific Data, 2017). Artikel ini menjadi atribusi dataset di luar empat sampai lima jurnal wajib. [DOI](https://doi.org/10.1038/sdata.2017.171) · [Naskah lengkap](https://pmc.ncbi.nlm.nih.gov/articles/PMC5704676/).

### 13.2 Template dan formulir resmi

- [Template proposal](https://docs.google.com/document/d/1zf5kuzavc8mPy3I9FKzVp66BXAMQcxgG/edit?usp=sharing&ouid=110489118676252437379&rtpof=true&sd=true).
- [Template kemajuan](https://docs.google.com/document/d/1R60coQmKBlVpGDuuDcZMPw2Fyu7fD4bj/edit?usp=sharing&ouid=110489118676252437379&rtpof=true&sd=true).
- [Template laporan akhir](https://docs.google.com/document/d/15HkHUeWlNdCbGYW5T-LW7xvYLG3fv26T/edit?usp=sharing&ouid=110489118676252437379&rtpof=true&sd=true).
- [Formulir penggunaan Generative/Agentic AI](https://docs.google.com/document/d/1opciHqDc_nzCCbMPh2E1ODdE-3J7L6Uaz_kN_CKsDpc/edit?tab=t.0).

Gunakan versi template yang berlaku pada saat pengumpulan. Tautan pengumpulan tersedia melalui Google Classroom.

### 13.3 Rujukan metode dan perangkat lunak tambahan

Gunakan rujukan berikut untuk menjelaskan pilihan arsitektur dan implementasi. Syarat empat sampai lima jurnal untuk proposal tetap mengikuti bagian 3.2. Lihat juga [ilustrasi GNN Design Space](https://raw.githubusercontent.com/snap-stanford/GraphGym/master/docs/overview.png) yang tercantum pada template proposal.

- You, J., Ying, Z. (Rex), dan Leskovec, J. (2020). _Design Space for Graph Neural Networks_. NeurIPS 33. [Rekaman proceedings resmi](https://proceedings.neurips.cc/paper_files/paper/2020/hash/c5c3d4fe6b2cc463c7d7ecba17cc9de7-Abstract.html), [naskah penulis](https://arxiv.org/abs/2011.08843). Landasan eksplorasi desain; nama Ying mengikuti rekaman proceedings, yang berbeda dari nama Rex pada arXiv.
- Hu, Z., Dong, Y., Wang, K., dan Sun, Y. (2020). _Heterogeneous Graph Transformer_. WWW 2020. [Naskah penulis dan keterangan venue](https://arxiv.org/abs/2003.01332). HGT adalah kandidat; hasil paper pada dataset lain bukan hasil EduGuard.
- Dokumentasi PyTorch Geometric: [HGTConv](https://pytorch-geometric.readthedocs.io/en/latest/generated/torch_geometric.nn.conv.HGTConv.html), [HeteroConv](https://pytorch-geometric.readthedocs.io/en/latest/generated/torch_geometric.nn.conv.HeteroConv.html), [SAGEConv](https://pytorch-geometric.readthedocs.io/en/latest/generated/torch_geometric.nn.conv.SAGEConv.html), [GATv2Conv](https://pytorch-geometric.readthedocs.io/en/latest/generated/torch_geometric.nn.conv.GATv2Conv.html), [TransformerConv](https://pytorch-geometric.readthedocs.io/en/latest/generated/torch_geometric.nn.conv.TransformerConv.html). Dokumentasi `latest` yang dibaca pada 5 Desember 2026 menampilkan versi 2.9.0; versi environment proyek belum ditetapkan/dipasang dalam revisi README ini. Cocokkan API dengan versi yang benar-benar dipakai dan simpan lock/manifest.

### 13.4 Data dan konteks kampus

- OULAD menyediakan tujuh tabel dan penjelasan tiap kolom. [Dataset OULAD](https://research.stem.open.ac.uk/ouanalyse/dataset/) · [Kamus data](https://research.stem.open.ac.uk/ouanalyse/open-dataset-more/).
- Untuk latar belakang UNESA, lihat [peluncuran SIKAT](https://www.unesa.ac.id/unesa-luncurkan-sikat-punya-fungsi-early-warning-system-untuk-deteksi-dini-hambatan-studi-mahasiswa), [VINESA](https://unesa.ac.id/tingkatkan-kualitas-pembelajaran-daring-dan-dorong-pemeringkatan-kampus-unesa-adakan-workshop-optimalisasi-pembelajaran-melalui-vinesa/), dan [layanan e-learning](https://www.unesa.ac.id/page/id/e-learning).

Tim menggunakan panduan desain eksperimen, GNN, dan pemeriksaan referensi saat menyusun rancangan. Catat penggunaan AI pada formulir UAS. Rujukan perangkat pendukung adalah Kassis, Agarwal, He, Patel, dan Brueckner (2026), _Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents_. [DOI 10.48550/arXiv.2609.00065](https://doi.org/10.48550/arXiv.2609.00065).

## 14. Keputusan yang masih diperlukan

Penerimaan Edge Classification untuk R09 menunggu konfirmasi Pak Ibnu. Link Prediction memprediksi keberadaan hubungan; tugas ini memberi kelas pada busur pendaftaran yang sudah diketahui.

| Kapan                          | Pokok                                                                                              | Tindakan tim                                                                                                                                   |
| ------------------------------ | -------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| Saat riset dimulai             | Protokol eksperimen dan validasi temporal                                                          | Tim memfinalkan protokol bersama setelah audit awal dan sebelum evaluasi uji                                                                   |
| Sebelum menetapkan split       | Periode 2013B/2013J/2014J dan pengecualian awal 2014B                                              | Periksa tumpang tindih, tanggal awal dan akhir, waktu ketersediaan label, serta cakupan modul. Ubah split atau batasi klaim jika diperlukan    |
| Sebelum membuat fitur          | Waktu rilis nilai, metadata, dan perubahan profil                                                  | Tetapkan sumber waktu yang dapat diaudit. Gunakan aturan _strict_ untuk analisis utama dan tuliskan asumsi _score-aware_ secara terpisah       |
| Sebelum menjalankan eksperimen | Cakupan O7, hyperparameter, jumlah head, horizon regresi, penyebut coverage, dan jendela aktivitas | Tetapkan pilihan dalam konfigurasi. Beri nama dan hipotesis untuk setiap alternatif                                                            |
| Sebelum memakai R13            | BidangKeilmuan                                                                                     | Simpan sumber pemetaan modul atau tandai bidang sebagai `unknown`                                                                              |
| Setelah pengolahan data        | Statistik data, jumlah simpul dan busur, `K_*`, `d_E`, mask, dan cakupan regresi         | Isi dari manifest dan hasil audit pada tiap split dan cutoff                                                                                   |
| Saat melaporkan kemajuan       | Implementasi GNN, pelatihan, pemilihan model, reproduksi, dan pengumpulan                          | Tautkan bukti untuk setiap pekerjaan yang telah selesai                                                                                        |
| Sebelum pengumpulan proposal   | Identitas dan pembagian peran                                                                      | Periksa nama dan NIM di bagian 10, pasangkan peran Orang 1–4 dengan nama anggota, dan cantumkan repo resmi pada proposal                       |
| Sebelum pengumpulan proposal   | Persetujuan judul, ketentuan kompetisi R11, dan pencarian dataset Indonesia                        | Simpan bukti persetujuan, hasil penelusuran topik, serta alasan memakai OULAD                                                                  |
| Sebelum setiap pengumpulan     | Sesi, jam, tautan, dan lampiran                                                                    | Periksa Classroom, template kemajuan atau akhir, dan formulir AI sesuai tahap                                                                  |
| Sesudah tim memeriksa README   | Proposal dan tiga slide                                                                            | Gunakan hasil telaah proposal untuk menyunting bagian yang terdampak oleh perubahan busur target. Selaraskan tiga slide pada tahap berikutnya |

## 15. Perubahan dari rancangan awal

Perbandingan berikut menjelaskan mengapa notebook EDA lama, proposal awal, dan rancangan saat ini menyebut model serta cutoff yang berbeda.

| Temuan lama                                                                            | Perbaikan                                                                                                                                                                                  |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Rancangan sebelumnya memakai simpul Pendaftaran untuk Node Prediction                              | Pilihan terbaru adalah Edge Classification pada busur Enrollment. Penerimaan R09 menunggu konfirmasi Pak Ibnu. Fitur dan label mengikuti kunci pendaftaran                  |
| README awal menetapkan dua lapisan GraphSAGE. Proposal awal menetapkan dua lapisan HGT | Bandingkan A/B/C pada kedalaman 1–4. C1 sama dengan B1 sehingga ada 11 konfigurasi unik                                                                                                    |
| README awal memakai hari 28/56/84. Proposal sudah memakai persentase durasi            | Gunakan 10/20/30% untuk eksperimen utama. Simpan hasil hari tetap sebagai EDA lama                                                                                                         |
| Rancangan awal memakai 12 komponen pendaftaran                                         | Usulan baru memuat 19 komponen dasar sebelum tambahan dan mask. R5 memiliki lima atribut dasar dan R6 memiliki empat                                                                       |
| Waktu ketersediaan skor belum dirinci                                                  | Analisis utama menutup skor dengan waktu rilis tak diketahui. Sensitivitas memakai asumsi rilis eksplisit. Simpan skor mentah, urutan, rata-rata tertimbang teramati, dan cakupan bobot    |
| Profil kategori bersifat opsional                                                      | Skema inti mencakup tipe profil, jenis asesmen dan sumber belajar, serta bidang keilmuan. Profil mengikuti pendaftaran dan hari prediksi                                                   |
| HGT disebut opsi lanjutan                                                              | HGT, HeteroConv, hybrid dibandingkan dengan kontrol input atribut; O0–O7 dan cakupan O7 eksplisit                                                                                          |
| Evaluasi dan penghapusan komponen terbatas                                             | Pilih model dengan AP validasi. Pilih ambang dengan Macro F1, lalu recall jika seri. Rencana penuh mencakup tiga seed dan 99 pelatihan arsitektur awal. Rincian ablation ada di bagian 8.4 |
| Pembagian periode awal belum menjelaskan kapan label tersedia                          | Periksa tumpang tindih 2013B/2013J, waktu ketersediaan label, pemisahan mahasiswa, dan tanggal prediksi tiap penyelenggaraan sebelum menetapkan split                                      |
