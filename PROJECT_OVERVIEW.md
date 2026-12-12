# Project Overview EduGuard

Proyek UAS Graf Sains Data, S1 Sains Data, Universitas Negeri Surabaya.

EduGuard memperkirakan risiko gagal atau mengundurkan diri pada setiap pendaftaran mata kuliah yang masih aktif. Dokumen ini mencatat rancangan graf, pembagian data, dan cara menilai model. Evaluasi cutoff 20% sudah menghasilkan perbandingan B3 (HeteroConv tiga lapis)–O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya) dengan Logistic Regression.

## Status proyek

| Tahap                                   | Keluaran                                                                                                                                                                                                                                  |
| --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Proposal                                | Seluruh butir proposal selesai menurut konfirmasi tim. [Dokumen proposal](docs/GSD-Proposal.docx)                                                                                                                                         |
| EDA, preprocessing, dan konstruksi graf | Notebook 01–02 menghasilkan snapshot 10%, 20%, dan 30%. ENA pada notebook 02 membahas topologi, sparsity, sentralitas, komunitas, dan perbedaan label pada pendaftaran yang berbagi materi di cutoff 20%.                                 |
| Arsitektur dan kedalaman                | Notebook 04–14 membandingkan 11 konfigurasi pada cutoff 20%. B3 (HeteroConv tiga lapis)–O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain) memiliki rata-rata AP validasi tertinggi pada tahap ini (0,6382).                                                                                                      |
| Operator per relasi                     | Notebook 15–22 membandingkan O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil) pada B3 (HeteroConv tiga lapis). Bersama tahap arsitektur, rekap memuat 18 konfigurasi GNN dan 54 pelatihan. B3 (HeteroConv tiga lapis)–O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya) terpilih dengan rata-rata AP validasi 0,6550 dari seed 42, 123, dan 2026. Selisihnya 0,0168 terhadap B3 (HeteroConv tiga lapis)–O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain). |
| Evaluasi cutoff 20% | Notebook 03 membandingkan Logistic Regression, XGBoost, dan MLP. Notebook 23 mengevaluasi B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) bersama Logistic Regression. Rekap empat model dibuat di Notebook 03 setelah hasil Notebook 23 tersedia. Set uji berisi 8.149 pendaftaran dengan prevalensi risiko 37,32%. |
| Evaluasi cutoff 10% dan 30% | Notebook 24 dan 25 mengevaluasi empat model. Notebook 26 merekap enam metrik dari ketiga cutoff. |
| Ablation cutoff 20% | Empat varian selesai diuji. Varian tanpa R6 memperoleh AP tertinggi (0,6685). |
| Perbandingan deteksi risiko | Notebook 28 membandingkan perubahan prediksi B3-O6 lengkap (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) dan tanpa R6 pada 8.149 pendaftaran uji. |
| Pekerjaan berikutnya | Susun laporan akhir. |

| Metrik uji | B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) | Logistic Regression | XGBoost | MLP Tabular |
| --- | ---: | ---: | ---: | ---: |
| Average Precision (AP) | 0,6590 ± 0,0020 | 0,6205 | 0,6046 ± 0,0027 | 0,6226 ± 0,0024 |
| ROC AUC | 0,7470 | 0,7154 | 0,6960 | 0,7169 |
| Accuracy | 0,6989 | 0,6618 | 0,6717 | 0,6693 |
| Macro F1 | 0,6822 | 0,6474 | 0,6387 | 0,6518 |
| Precision kelas risiko | 0,5908 | 0,5412 | 0,5697 | 0,5539 |
| Recall kelas risiko | 0,6290 | 0,6156 | 0,4963 | 0,5982 |

![Grafik batang enam metrik uji untuk empat model pada cutoff 20%](outputs/figures/metrik_uji_cutoff_20.svg)

Keempat model dievaluasi pada 8.149 pendaftaran uji dengan cutoff 20%. Untuk B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya), XGBoost, dan MLP, tabel menampilkan rata-rata dari tiga seed (42, 123, dan 2026), dengan simpangan baku khusus untuk AP. Logistic Regression dijalankan sekali. [Ringkasan uji](outputs/experiments/cutoff_20_evaluasi_uji_tabular/ringkasan_uji.csv)

AP dan ROC AUC dihitung dari skor risiko. Accuracy, Macro F1, precision, dan recall dihitung dari kelas prediksi setelah threshold dari data validasi diterapkan. [Rekap validasi GNN](outputs/experiments/cutoff_20_b3_rekap_operator/ringkasan_AP.csv)

### Hasil antar-cutoff

| Cutoff | Pendaftaran uji | AP B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) | Baseline tabular terbaik | AP baseline | Selisih AP (poin persentase) |
| --- | ---: | ---: | --- | ---: | ---: |
| 10% | 8.403 | 0,5828 ± 0,0025 | Logistic Regression | 0,5848 | -0,19 |
| 20% | 8.149 | 0,6590 ± 0,0020 | MLP Tabular | 0,6226 | +3,64 |
| 30% | 7.853 | 0,6902 ± 0,0029 | Logistic Regression | 0,6515 | +3,87 |

Logistic Regression memperoleh AP tertinggi pada cutoff 10%. B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) memperoleh AP tertinggi pada cutoff 20% dan 30%. Setiap cutoff mencakup pendaftaran yang masih aktif pada hari prediksi, sehingga jumlah pendaftaran uji berbeda. [Notebook 26](notebooks/26_Perbandingan_Cutoff.ipynb) dan [Rekap enam metrik](outputs/experiments/perbandingan_cutoff/ringkasan_metrik.csv)

### Ablation pada cutoff 20%

B3-O6 lengkap (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) dan tiga varian penghapusan edge diuji pada cutoff 20%. Penghapusan mencakup arah balik, dengan fitur dan label Enrollment (R1) tetap tersedia.

| Varian | AP uji (rata-rata ± SD) | Selisih AP (poin persentase) |
| --- | ---: | ---: |
| B3-O6 lengkap (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) | 0,6593 ± 0,0016 | 0,00 |
| Tanpa R5 | 0,6493 ± 0,0137 | −0,99 |
| Tanpa R6 | 0,6685 ± 0,0039 | +0,93 |
| Tanpa R5 dan R6 | 0,6560 ± 0,0199 | −0,33 |

AP tanpa R6 naik pada ketiga seed. Pada seed 123, jumlah kasus risiko yang terdeteksi bertambah 160 dan peringatan keliru bertambah 268. Pada seed 42 dan 2026, jumlah kasus risiko yang terdeteksi masing-masing turun 75 dan 23. Ringkasan pengumpulan asesmen tetap tersedia pada R1. Ablation ini mencerminkan cutoff 20%. [Notebook 27](notebooks/27_Ablation_Study.ipynb), [Notebook 28](notebooks/28_Perbandingan_Deteksi_Risiko.ipynb) dan [Rekap ablation](outputs/experiments/cutoff_20_ablation/ringkasan_uji.csv)

## 1. Tujuan dan ruang lingkup

### 1.1 Satu prediksi per pendaftaran mata kuliah

Di OULAD, satu penyelenggaraan (_presentation_) adalah satu modul yang dibuka pada satu periode. Setiap mahasiswa yang terdaftar pada penyelenggaraan itu memiliki satu busur `Enrollment` dari `Student` ke `ModulePresentation`, dengan kunci `(id_student, code_module, code_presentation)`. Jika seorang mahasiswa mengambil dua modul, model memberi dua skor risiko, masing-masing untuk pendaftaran yang masih aktif pada hari prediksi.

Judul pada proposal :

> EduGuard: Deteksi Dini Risiko Kegagalan Akademik Mahasiswa Menggunakan Heterogeneous Graph Neural Network sebagai Prototipe Pendukung Early Warning System UNESA.

Kelas risiko mencakup `Fail` dan `Withdrawn`. OULAD mencatat hasil pendaftaran pada modul tersebut. Status `Withdrawn` sendiri tidak menjelaskan alasan mahasiswa mengundurkan diri, kemampuannya, atau status studinya di universitas.

| Komponen               | Rancangan penelitian                                                                                                                                                            |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Keluaran utama         | Notebook, data olahan, graf, konfigurasi, prediksi, visualisasi, dan laporan UAS                                                                                                |
| Tugas utama            | Edge Classification. Model mengklasifikasikan risiko setiap busur `Enrollment` yang aktif saat cutoff                                                                           |
| Label biner            | Kelas 1 mencakup `Fail` dan `Withdrawn`. Kelas 0 mencakup `Pass` dan `Distinction`                                                                                              |
| Label asli             | Simpan `final_result` empat kelas dan encoding empat kelas secara terpisah dari input                                                                                           |
| Tugas tambahan         | Edge Regression untuk skor asesmen mendatang. Jika jadwal dan label mendukung, bandingkan klasifikasi saja (_single-task_) dengan klasifikasi dan regresi bersama (_multitask_) |
| Ontologi inti          | 12 tipe simpul dan 13 relasi maju (R1–R13). Dengan arah balik, ada 26 tipe busur terarah                                                                                        |
| Cutoff utama           | `t = floor(p × module_presentation_length)`, `p ∈ {0.10, 0.20, 0.30}`                                                                                                           |
| Cutoff pada EDA lama   | Hari 28/56/84 hanya untuk EDA lama                                                                                                                                              |
| Arsitektur             | A memakai Heterogeneous Graph Transformer (HGT). B memakai HeteroConv dengan operator per relasi. C memakai HeteroConv di lapisan pertama lalu HGT                              |
| Kedalaman dan operator | 1–4 lapisan menghasilkan 11 susunan arsitektur unik. O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil) mengatur operator pada blok HeteroConv                                                                               |
| Ketersediaan nilai     | Analisis utama memakai aturan _strict temporal_. Pengujian _score-aware_ memakai asumsi waktu rilis yang ditetapkan sebelum eksperimen                                          |
| Data                   | OULAD untuk pengembangan, pelatihan, dan evaluasi prototipe UAS                                                                                                                 |
| Pemilihan model        | Pilih model menurut Average Precision (AP) pada data validasi. Buka data uji setelah model dan threshold keputusan ditetapkan                                                   |
| Dashboard              | Opsional setelah keluaran penelitian selesai                                                                                                                                    |

### 1.2 Pertanyaan dan tujuan penelitian

Kolom pertanyaan penelitian pada template memuat satu pertanyaan payung.

> Seberapa baik GNN heterogen mendeteksi risiko gagal atau mengundurkan diri dari mata kuliah dibandingkan model tabular ketika keduanya menggunakan data yang tersedia pada awal perkuliahan?

Tim menjawab pertanyaan tersebut melalui empat subpertanyaan berikut.

| ID  | Subpertanyaan                                                                  | Bukti yang direncanakan                                                                                               |
| --- | ------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------- |
| RQ1 | Seberapa baik GNN mendeteksi kelas risiko dibandingkan model tabular?          | Bandingkan AP GNN dengan kelas mayoritas, Logistic Regression, XGBoost, dan MLP pada pendaftaran dan cutoff yang sama |
| RQ2 | Bagaimana pilihan operator per relasi memengaruhi prediksi?                    | Bandingkan O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil) dan kendalikan atribut busur yang dapat dibaca setiap operator                                       |
| RQ3 | Bagaimana jumlah dan susunan lapisan memengaruhi prediksi?                     | Bandingkan A1 (HGT satu lapis)–A4 (HGT empat lapis), B1 (HeteroConv satu lapis)–B4 (HeteroConv empat lapis), dan C2 (HeteroConv satu lapis diikuti HGT satu lapis)–C4 (HeteroConv satu lapis diikuti HGT tiga lapis)                                                                                    |
| RQ4 | Apakah tugas tambahan memprediksi skor asesmen memperbaiki klasifikasi risiko? | Bandingkan klasifikasi saja dengan model dua tugas pada masukan dan sampel klasifikasi yang sama                      |

Untuk setiap perbandingan, tim mencatat hipotesis, perubahan konfigurasi, hasil validasi, dan kesalahan prediksi. Jika model tabular mengungguli GNN, hasil itu tetap menjawab RQ1.

### 1.3 Keluaran penelitian

| Keluaran          | Isi yang harus tersedia                                                                                   |
| ----------------- | --------------------------------------------------------------------------------------------------------- |
| Data olahan OULAD | Kunci enrollment, eligibility, cutoff persen dan hari aktual, fitur, mask, label terpisah, manifest split |
| Graf              | Kamus 12 tipe simpul dan 13 relasi beserta arah balik, diagram, serta jumlah aktual per split dan cutoff  |
| Eksperimen        | Baseline dan kandidat GNN, konfigurasi A/B/C dan O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil), seed, checkpoint, log dan biaya komputasi         |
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

| ID  | Pekerjaan                 | Bukti penyelesaian                                                                                                                                                                                                | Penanggung jawab               |
| --- | ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ |
| E01 | Akuisisi OULAD            | Tujuh tabel dapat dibaca. Manifest mencatat URL, waktu unduh, lisensi, checksum (sidik berkas), dan jumlah baris                                                                                                  | Orang 2                        |
| E02 | Pemeriksaan data          | Kamus data dan pemeriksaan kunci penggabungan tersedia. Notebook menampilkan jumlah data kosong, distribusi label, rasio kelas, kelangkaan interaksi, dan pencilan                                                | Orang 2                        |
| E03 | Target dan pembagian data | Manifest mengaitkan label busur dengan kunci pendaftaran aktif, waktu prediksi, periode usulan dan periode akhir. Audit mencatat waktu ketersediaan label dan memastikan tidak ada mahasiswa pada dua split       | Orang 3 dan 4                  |
| E04 | Fitur temporal            | Untuk setiap cutoff 10/20/30%, manifest mencatat hari aktual, fitur aktif, dan mask. Parameter transformasi hanya dipelajari dari data latih                                                                      | Orang 3                        |
| E05 | Graf                      | Kamus mencakup 12 tipe simpul, 13 relasi maju, dan 13 balik. Jumlah aktual per tipe tercatat untuk setiap split, penyelenggaraan, dan cutoff                                                                      | Orang 3                        |
| E06 | Baseline                  | Majority, Logistic Regression, XGBoost dan MLP menghasilkan prediksi pada sampel uji sebanding                                                                                                                    | Orang 4                        |
| E07 | Perbandingan GNN          | Konfigurasi, seed, checkpoint, dan log menunjukkan arsitektur A/B/C, kedalaman 1–4, serta operator O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil) yang diuji. Laporan menyebut kombinasi yang dilewati beserta alasannya                                   | Orang 4                        |
| E08 | Evaluasi                  | Hasil per cutoff mencakup AP, metrik pendukung, matriks kebingungan, rata-rata dan simpangan baku tiga seed, pengujian atribut, dan ablation. Sertakan hasil regresi jika dijalankan                              | Orang 4                        |
| E09 | Audit kebocoran           | Hasil pemeriksaan bagian 9 tersedia. Setiap kegagalan disertai perbaikan atau batas kesimpulan yang terdampak                                                                                                     | Orang 3 dan 4                  |
| E11 | Proposal                  | Seluruh kolom template terisi, termasuk 4–5 jurnal yang memenuhi syarat. Jenis tugas, diagram graf, label, dan keluaran model konsisten dengan Edge Classification pada busur `Enrollment`, dengan konfirmasi R09 | Semua, dikoordinasikan Orang 1 |
| E12 | Reproduksi                | Anggota lain menjalankan ulang notebook dengan data, konfigurasi, lingkungan, dan manifest yang terdokumentasi. Selisih hasil berada dalam toleransi yang dilaporkan                                              | Semua                          |
| E13 | Penyerahan                | Simpan bukti pengumpulan, commit pada `main`, presentasi, laporan, dan formulir AI sesuai tahap UAS                                                                                                               | Semua, dikoordinasikan Orang 1 |

E10 adalah nomor lama untuk scraping kurikulum UNESA. Tim menunda pekerjaan itu agar dapat menyelesaikan sistem dengan OULAD. R19 tetap tercantum sebagai peluang nilai tambahan.

Urutan eksperimen dimulai dari perbandingan awal Logistic Regression dan satu GNN pada cutoff 20%, dilanjutkan dengan perbandingan A/B/C untuk klasifikasi busur, lalu pengujian operator dan komponen graf. Regresi, kalibrasi, dashboard, dan operator lain seperti R-GCN dapat menyusul sesuai hasil audit dan anggaran. Catat hipotesis sebelum memperluas eksperimen.

### Status berdasarkan artefak

| ID  | Status                  | Bukti atau pekerjaan tersisa                                                                                                                                                                      |
| --- | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| E01 | Data tersedia           | Tujuh CSV OULAD terbaca. Notebook 01 mencatat ukuran dan checksum berkas.                                                                                                                         |
| E02 | Selesai                 | [Notebook 01](notebooks/01_EduGuard_EDA_dan_Preprocessing.ipynb) memuat EDA tujuh CSV, audit data, dan EDA setelah preprocessing.                                                                 |
| E03 | Implementasi selesai    | Notebook 01 memisahkan mahasiswa antarsplit dan mencocokkan label dengan pendaftaran. Waktu ketersediaan label lintas periode masih menjadi batas evaluasi.                                       |
| E04 | Selesai                 | Snapshot fitur tersedia untuk cutoff 10%, 20%, dan 30%. Parameter transformasi diambil dari data latih.                                                                                           |
| E05 | Selesai                 | [Notebook 02](notebooks/02_EduGuard_Konstruksi_Graf.ipynb) memeriksa 48 graf pada tiga cutoff dan menampilkan contoh satu pendaftaran. ENA memakai data latih dan validasi pada cutoff 20%.       |
| E06 | Sebagian | Logistic Regression, XGBoost, dan MLP sudah diuji pada cutoff 20% di Notebook 03. Prediksi kelas mayoritas masih tercatat dalam rencana. |
| E07 | Selesai pada cutoff 20% | [Notebook 22](notebooks/22_Evaluasi_Operator_HeteroConv.ipynb) merangkum 54 pelatihan GNN dan memilih B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) berdasarkan AP validasi.                                                                         |
| E08 | Evaluasi tiga cutoff selesai | [Notebook 26](notebooks/26_Perbandingan_Cutoff.ipynb) merekap hasil cutoff 10%, 20%, dan 30%. Ablation cutoff 20% dan perbandingan deteksi risiko selesai di Notebook 27 dan 28. |
| E09 | Sebagian                | Pemeriksaan mahasiswa antarsplit, cutoff fitur, dan konsistensi label sudah ada. Ketersediaan label pada tanggal prediksi lintas periode masih perlu dibuktikan untuk klaim evaluasi kronologis.  |
| E11 | Selesai menurut tim     | Checklist proposal dicatat sebagai selesai berdasarkan konfirmasi tim. [Dokumen proposal](docs/GSD-Proposal.docx)                                                                                 |
| E12 | Bukti diperlukan        | README mencatat urutan menjalankan notebook. Hasil reproduksi per anggota masih perlu dicatat.                                                                                                    |
| E13 | Bukti diperlukan        | Bukti penyerahan, berkas laporan akhir, dan formulir mengikuti tahapan pengumpulan.                                                                                                               |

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

Hitung aktivitas pada hari `[0,t_o]`. `avg_daily_clicks = total_clicks/(t_o+1)`. `active_days` menghitung hari unik dengan klik positif, meski mahasiswa membuka beberapa sumber pada hari yang sama. `last_activity_day` adalah hari terakhir dengan klik positif dan `inactivity_days = t_o − last_activity_day`. Simpan aktivitas sebelum hari 0 untuk audit. Jika aktivitas itu diuji, catat jendela dan penyebut baru. Gunakan log1p pada total dan rata-rata klik harian sebelum standardisasi. Tabel pendaftaran menyimpan angka asli.

Pertahankan lima fitur tambahan dari rancangan lama: `submitted_assessment_count`, `late_submission_ratio`, `no_submission`, `late_ratio_undefined`, dan `no_activity`. Hitung rasio terlambat hanya untuk pengumpulan yang tenggatnya diketahui. Jika penyebut nol, isi rasio dengan nol dan aktifkan `late_ratio_undefined`. Jika belum ada aktivitas, tetapkan `last_activity_day = -1` dan `inactivity_days = cutoff_day + 1` sebelum scaling, lalu aktifkan `no_activity`.

Simpan urutan mask per eksperimen. Mask yang mungkin diperlukan mencakup data registrasi atau fitur sumber yang kosong, `no_observed_score`, `score_change_undefined` (kurang dari dua skor), dan `weight_coverage_undefined`. Pisahkan skor nol yang teramati dari nilai yang belum tersedia.

Dalam skenario _strict temporal_, nonaktifkan sepuluh komponen nilai beserta turunannya jika waktu rilis tidak diketahui. Simpan daftar fitur aktif, mask, aturan imputasi, dan lebar masukan aktual (`d_E`) sebelum dimasukkan ke decoder.

#### Akses sumber belajar (#### R5)

Untuk setiap pasangan `(enrollment_key, resource_key)`, simpan lima fitur dalam urutan `[total_clicks, active_days, first_access_day, last_access_day, recency]`. Bentuk busur dari interaksi yang sudah teramati. Akses pertama dan terakhir mengacu pada hari dengan klik positif, dan `recency = t_o − last_access_day`. Gunakan `id_site` bersama kunci penyelenggaraan. Periksa baris nol dan duplikat sebelum menghitung fitur.

#### Pengumpulan asesmen (#### R6)

Setiap pengumpulan yang sah sampai cutoff memiliki empat slot dasar `[score, date_submitted, submission_delay, score_available]`. Hitung `submission_delay = date_submitted − due_date`. Nilai negatif berarti tugas dikumpulkan lebih awal. Jika tenggat kosong, gunakan nilai netral dan mask tambahan `due_date_missing`. Pada skenario ketat, isi submission_delay dengan 0 dan due_date_missing dengan 1 karena ketersediaan tenggat belum terverifikasi. Rasio keterlambatan R1 dan selisih hari R6 dari tenggat CSV hanya tersedia di folder sensitivitas_tenggat. R1 utama tidak membawa one-hot profil karena profil tersedia lewat R8 sampai R10.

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
3. **Hasilkan satu skor risiko per pendaftaran.** Bandingkan model pada pembagian mahasiswa dan cutoff yang sama. Pilih model dan threshold keputusan dari data validasi. Catat kunci pendaftaran, hari prediksi, skor, dan kelas hasil prediksi (bagian 8).

Jika data UNESA tersedia dan prototipe siap, tim dapat mencocokkan kunci pendaftaran, definisi hasil studi, serta waktu pencatatan aktivitas dan nilai dengan data kampus. Akurasi pada mahasiswa UNESA perlu diuji menggunakan data kampus yang berizin.

## 7. Desain graf dan GNN

Gunakan kamus ini untuk membangun graf pada E04–E07. Catat jumlah simpul dan busur aktual per split dan cutoff, termasuk tipe dengan nol anggota. Untuk setiap eksperimen penghapusan komponen (_ablation_), catat kembali tipe dan fitur yang tersisa.

### 7.1 Kamus node, kunci, dan konteks profil

| Tipe node          | Kunci                                             | Fitur input awal dan dimensi sebelum proyeksi                                                       |
| ------------------ | ------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| Student            | `id_student`                                      | Konstanta `1` (`d=1`); tanpa embedding ID terlatih. Profil yang berubah tidak disatukan ke node ini |
| Module             | `code_module`                                     | One-hot kode kategori modul (`K_module`, termasuk unknown); bukan angka kontinu atau outcome modul  |
| ModulePresentation | `(code_module, code_presentation)`                | `module_presentation_length` (`d=1`); konteks modul/periode melalui R2/R7                           |
| AcademicPeriod     | `code_presentation`                               | Tahun numerik dan musim B/J (`d=1+K_season`); tanpa embedding periode unik terlatih                 |
| LearningResource   | `(code_module, code_presentation, id_site)`       | Konstanta `1` pada eksperimen cutoff 20%. Jenis melalui R12.                                        |
| Assessment         | `(code_module, code_presentation, id_assessment)` | Konstanta `1` pada eksperimen cutoff 20%. Jenis melalui R11.                                        |
| Region             | Nilai kategori `region` yang dinormalisasi        | One-hot `K_region`                                                                                  |
| IMDBand            | Nilai kategori `imd_band`                         | One-hot `K_imd`; missing bukan kategori deprivasi nyata                                             |
| EducationLevel     | Nilai kategori `highest_education`                | One-hot `K_education`                                                                               |
| AssessmentType     | `assessment_type`                                 | One-hot `K_assessment_type` (TMA/CMA/Exam sesuai data)                                              |
| ResourceType       | `activity_type`                                   | One-hot `K_activity`                                                                                |
| FieldOfStudy       | Label bidang dari sumber pemetaan modul           | One-hot `K_field`. Gunakan `unknown` untuk modul yang bidangnya belum terverifikasi                 |

Proyeksikan fitur tiap tipe dengan Linear/MLP `d_type → 64`. Pelajari pengodean kategori dari data latih saja. Simpan slot khusus untuk _missing_ dan _unknown_. Kategori yang baru terlihat di data uji masuk ke _unknown_. Jika metadata dinonaktifkan, catat apakah model mengisi slot dengan konstanta atau memakai satu fitur konstan bernilai `1`.

Tujuh CSV OULAD tidak memuat bidang ilmu. Gunakan Social Sciences untuk AAA, BBB, GGG dan STEM untuk CCC, DDD, EEE, FFF, sesuai [Tabel 8 studi OULAD](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2026.1917092/full#T8) yang merujuk Tabel 1 Kuzilek dkk. (2017). Kode di luar pemetaan diberi unknown.

Wilayah, IMDBand, dan TingkatPendidikan masuk melalui R8–R10. Jika diuji, `age_band` menjadi fitur tambahan pada busur `Enrollment` (`+K_age` di luar 19 dimensi). `gender` dan `disability` hanya tersedia untuk audit atau varian terpisah sesuai izin. Ketiganya tidak menambah tipe simpul. Jika kategori profil juga masuk langsung ke fitur busur pendaftaran, catat salinan itu agar pengujian tanpa profil dapat menghapusnya.

Setiap busur profil R8–R10 menyimpan `(id_student, code_module, code_presentation, category)`. Gunakan modul dan periode untuk menyaring profil saat membangun snapshot. Arahkan profil kosong ke kategori khusus _missing_ atau gunakan mask. Periksa duplikasi sebelum menggabungkan busur.

Seorang mahasiswa dapat memiliki catatan profil berbeda di dua penyelenggaraan. Jika keduanya terhubung ke simpul `Mahasiswa` yang sama, GNN dapat mencampur kedua profil meskipun setiap busur sudah diberi kode penyelenggaraan. Untuk rancangan awal, bangun subgraf untuk penyelenggaraan dan hari prediksi target. Ambil profil dari pendaftaran itu. Jika memakai satu graf untuk beberapa penyelenggaraan, saring pesan atau pisahkan representasinya agar profil lain tidak ikut. Penambahan riwayat lintas penyelenggaraan memerlukan audit waktu dan pengujian tersendiri.

#### Aturan Masukan E05

Untuk setiap cutoff, fit kosakata dan urutan kolom one-hot tiap tipe simpul dari CSV entitas train. Sediakan slot missing dan unknown walaupun tidak muncul di train. Gunakan missing untuk nilai kosong dan unknown untuk kategori baru. Pakai daftar yang sama pada validasi dan uji, simpan daftar tersebut bersama konfigurasi, lalu periksa kesamaan in_dim per tipe simpul.

Pada skenario ketat, Student, LearningResource, dan Assessment masing-masing memakai satu fitur konstan dan proyeksi 1 → 64. Dimensi 4 untuk LearningResource dan Assessment berlaku saat metadata diaktifkan.

### 7.2 Relasi graf dan arah balik

| ID  | Sumber             | Relasi               | Tujuan             |
| --- | ------------------ | -------------------- | ------------------ |
| R1  | Student            | enrolls_in           | ModulePresentation |
| R2  | Module             | offered_as           | ModulePresentation |
| R3  | ModulePresentation | provides             | LearningResource   |
| R4  | ModulePresentation | has                  | Assessment         |
| R5  | Student            | accesses             | LearningResource   |
| R6  | Student            | submits              | Assessment         |
| R7  | ModulePresentation | held_in              | AcademicPeriod     |
| R8  | Student            | lives_in             | Region             |
| R9  | Student            | has_deprivation_band | IMDBand            |
| R10 | Student            | has_prior_education  | EducationLevel     |
| R11 | Assessment         | is_of_type           | AssessmentType     |
| R12 | LearningResource   | is_of_type           | ResourceType       |
| R13 | Module             | belongs_to           | FieldOfStudy       |

R1 adalah busur target Enrollment. R6 mencatat pengumpulan oleh Student, dengan mata kuliah dan periode pada kunci pendaftaran. Graf menambahkan 13 relasi balik dengan ID `rev_R1` hingga `rev_R13`. Label risiko disimpan pada R1 maju. Lihat [Notebook 02](notebooks/02_EduGuard_Konstruksi_Graf.ipynb) untuk diagram dan [definisi ontologi](notebooks/eduguard_ontology.py) untuk nama yang dipakai di kode.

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

Ada 11 konfigurasi unik: empat HGT (A), empat HeteroConv dengan operator per relasi (B), dan tiga gabungan (C). Pada satu lapisan, C1 (HeteroConv satu lapis diikuti HGT  lapis) identik dengan B1 (HeteroConv satu lapis). Susunan lain, seperti HGT diikuti HeteroConv, hanya diuji jika ada hipotesis yang ingin dijawab. Tim memilih arsitektur dari hasil validasi.

### 7.4 Operator per relasi (O0–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil))

O0 adalah konfigurasi awal untuk blok HeteroConv. Tabel berikut berlaku untuk busur maju dan balik dengan parameter terpisah. Kelompok struktur dan profil berisi sepuluh relasi, yaitu R2, R3, R4, dan R7–R13.

| Relasi                                         | Layer HeteroConv pertama | Layer HeteroConv berikutnya (hingga 4) |
| ---------------------------------------------- | ------------------------ | -------------------------------------- |
| R1 dan rev_R1                                  | TransformerConv          | TransformerConv                        |
| R5 dan rev_R5                                  | GATv2Conv                | TransformerConv                        |
| R6 dan rev_R6                                  | TransformerConv          | TransformerConv                        |
| Sepuluh relasi struktur/profil beserta reverse | GraphSAGE (`SAGEConv`)   | GraphSAGE (`SAGEConv`)                 |

Pada kandidat B, tabel berlaku di setiap lapisan. Pada C, hanya lapisan pertama yang memakai HeteroConv. Seluruh lapisan A dan lapisan berikutnya pada C memakai HGT.

| ID  | Perubahan terhadap O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain) pada blok HeteroConv dan reverse                                                       | Hipotesis / tujuan                                                                   |
| --- | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| O0  | Gunakan tabel awal di atas                                                                                   | Acuan untuk menguji apakah operator yang dipilih per relasi membantu klasifikasi     |
| O1  | Semua relasi GraphSAGE                                                                                       | Apakah agregasi sederhana cukup?                                                     |
| O2  | Semua relasi TransformerConv                                                                                 | Apakah operator seragam yang mendukung edge attributes cukup?                        |
| O3  | R6 GATv2 pada semua blok HeteroConv                                                                          | Pengaruh cara memasukkan atribut asesmen ke attention/pesan                          |
| O4  | R5 TransformerConv pada semua blok HeteroConv                                                                | Pengaruh menghilangkan GATv2 awal pada R5                                            |
| O5  | R5 GATv2 pada semua blok HeteroConv                                                                          | Pengaruh mempertahankan GATv2 sepanjang kedalaman                                    |
| O6  | R1 dan arah baliknya memakai GATv2 di semua blok HeteroConv                                                  | Menguji pengaruh operator pada hubungan mahasiswa dengan penyelenggaraan mata kuliah |
| O7  | Usulan awal memakai GATv2 di semua blok HeteroConv untuk sepuluh relasi struktur dan profil, termasuk R8–R10 | Menguji perhatian pada struktur dan profil dengan operator R1/R5/R6 tetap seperti O0 |

Cakupan O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil) masih berupa usulan. Jika profil ikut diubah, hasil O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil) mengukur perubahan gabungan pada struktur dan profil. Untuk memisahkan pengaruhnya, O7a dapat mengubah tujuh relasi nonprofil saja (R2/R3/R4/R7/R11/R12/R13). Catat pilihan dan hipotesis sebelum eksperimen.

Jalankan satu kali setiap konfigurasi yang identik pada kondisi dan seed yang sama. Misalnya, O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain) dan O5 (GATv2Conv di semua lapis pada relasi akses materi) menghasilkan susunan yang sama pada B1 (HeteroConv satu lapis) dan pada tiap kandidat C karena R5 hanya melewati satu blok HeteroConv. Kesamaan operator pada satu relasi saja belum membuat dua model identik. Hitung jumlah eksperimen operator setelah keluarga dan kedalaman model dipilih.

GraphSAGE menguji apakah rata-rata pesan tetangga sudah cukup. Pada GATv2, atribut busur dapat memengaruhi bobot perhatian. Bila sebuah simpul hanya memiliki satu tetangga untuk suatu relasi, bobot softmax menjadi satu dan perubahan atribut pada jalur perhatian saja tidak mengubah pesan. Pada TransformerConv, atribut juga dapat masuk ke _key_ dan _value_, sehingga dapat mengubah isi pesan. Perbedaan inilah yang diuji lewat O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil).

### 7.5 Proyeksi, MESSAGE, agregasi, dan update

Linear/MLP memetakan fitur setiap tipe simpul ke 64 dimensi. Pada HeteroConv, operator relasi membentuk pesan `m_(u→v,r) = φ_r(h_u,h_v,e_uv)` jika mendukung atribut `e_uv`. Operator lainnya memakai fitur simpul dan struktur. GraphSAGE merata-ratakan pesan tetangga dalam satu relasi. GATv2 dan TransformerConv memakai bobot perhatian. Untuk menggabungkan keluaran dari beberapa relasi, usulan awal menetapkan `HeteroConv(aggr='mean')` secara eksplisit.

Usulan pembaruan untuk HeteroConv adalah `h_v_next = Dropout(ReLU(LayerNorm(skip_v(h_v) + mean_r(m_vr))))`. Gunakan satu jalur _skip_ `64→64` per tipe tujuan agar simpul tanpa pesan tetap membawa representasinya sendiri. Jika memakai jalur eksternal ini, nonaktifkan kontribusi _root_ internal pada SAGE/Transformer dan hindari residual ganda pada GATv2. Untuk relasi bipartit, tetapkan `add_self_loops=False` pada GATv2. HGT memiliki perhatian per tipe dan _skip_ internal. Saat implementasi, catat perbedaan normalisasi dan residual antararsitektur.

Untuk operator berbasis perhatian, usulan awal memakai empat _head_, masing-masing 16 dimensi, lalu menggabungkannya menjadi 64. Opsi merata-ratakan empat head yang masing-masing berdimensi 64 memiliki jumlah parameter berbeda. Catat jumlah head, cara penggabungan, dropout, jumlah parameter, dan waktu proses. Jika hipotesis membutuhkannya, tim dapat menguji dimensi 32/128, satu atau dua head, agregasi mean/sum, ReLU/GELU, LayerNorm/BatchNorm, penggunaan skip, dropout, atau laju belajar.

### 7.6 Kontrol edge attributes antararsitektur

Pada PyG standar, HGTConv menggunakan `x_dict` dan `edge_index_dict`. HGTConv dan SAGEConv tidak membaca langsung vektor numerik `edge_attr`. GATv2Conv dan TransformerConv dapat membacanya melalui `edge_dim`. Periksa argumen yang diteruskan ke setiap operator. Semua kandidat mendapat fitur busur Enrollment yang sama pada decoder, tanpa memasukkannya ke encoder pada perbandingan awal.

| Kondisi kontrol              | Aturan                                                                                                                                         | Interpretasi                                                                                  |
| ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Encoder tanpa atribut busur  | Samakan fitur simpul, struktur graf, dan kepala klasifikasi untuk A/B/C. Nonaktifkan atribut numerik R1, R5 dan R6                             | Membandingkan arsitektur pada informasi yang sama                                             |
| Encoder dengan atribut busur | Serahkan atribut R1, R5 dan R6 pada operator yang mendukungnya dengan aturan waktu yang sama                                                   | Mengukur kinerja konfigurasi lengkap. Selisih hasil dapat berasal dari akses terhadap atribut |
| Penghapusan fitur            | Uji terpisah penghapusan atribut R5/R6, ringkasan interaksi pada busur pendaftaran, dan keduanya sekaligus. Sertakan mask dan fitur turunannya | Memisahkan kontribusi atribut busur dari ringkasan pada busur target                          |

Untuk relasi O2/O7 yang tidak memiliki atribut numerik, jalankan operator tanpa `edge_dim` atau catat konstanta yang dipakai. Jika tim memodifikasi HGT atau SAGE agar membaca atribut, beri nama varian itu dan uji dengan kontrol yang sama. Samakan anggaran pencarian, split, seed, fitur yang tersedia, decoder, loss, dan aturan pemilihan. Laporkan jumlah parameter dan waktu proses setiap model meskipun dimensi tersembunyinya sama-sama 64.

#### Transformasi Atribut R5 Dan R6

Perbandingan arsitektur awal memakai encoder tanpa atribut busur. Pada eksperimen edge-aware, terapkan log1p pada total_clicks R5 sebelum standardisasi. Log1p tidak memerlukan fit. Fit StandardScaler pada atribut kontinu busur train per cutoff dan relasi, lalu gunakan skala yang sama pada validasi dan uji. Mask biner tetap 0 atau 1 dan slot R6 yang dinonaktifkan tetap netral. Simpan urutan atribut dan parameter scaler. Jika tidak ada busur train untuk suatu relasi, tunda penggunaan atribut relasi itu.

### 7.7 Klasifikasi busur pendaftaran dan pelatihan awal

Encoder menghasilkan vektor 64 dimensi untuk Mahasiswa dan PenyelenggaraanMataKuliah. Untuk setiap busur Enrollment aktif, gabungkan kedua vektor dengan fitur busur berdimensi d_E. Decoder MLP `(128 + d_E) → 64 → 32 → 2` menghasilkan dua logit. Hitung weighted cross-entropy hanya pada busur R1 aktif berlabel pada graf latih. Gunakan skor kelas risiko untuk AP dan threshold dari validasi. Busur balik R1 tidak menjadi sampel klasifikasi kedua. Struktur R1 dan arah balik boleh hadir sebagai informasi pendaftaran yang sudah diketahui; label dan informasi setelah cutoff tidak boleh masuk encoder.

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
| Validasi historis      | `2013J`        | Pilih model, checkpoint, dan threshold keputusan secara retrospektif                |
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
| 2     | A1 (HGT satu lapis)–A4 (HGT empat lapis), B1 (HeteroConv satu lapis)–B4 (HeteroConv empat lapis), C2 (HeteroConv satu lapis diikuti HGT satu lapis)–C4 (HeteroConv satu lapis diikuti HGT tiga lapis)                                                            | Gunakan O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain) pada B/C, dimensi 64, dan decoder yang sama. Untuk perbandingan arsitektur, gunakan kondisi encoder tanpa atribut busur pada bagian 7.6 |
| 3     | Uji O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil) pada keluarga dan kedalaman terpilih berdasarkan validasi            | Ubah hanya komponen yang diuji. Jalankan satu kali tiap susunan yang identik per kondisi dan seed                                                  |
| 4     | Ablation dan sensitivitas                                                      | Profil, reverse, R5/R6, atribut, uniform, nilai/jadwal, jika layak multitask                                                                       |
| 5     | Tetapkan model dan threshold dari validasi, lalu evaluasi pada data uji        | Laporkan hasil uji dengan pilihan yang sudah dikunci                                                                                               |

Tahap 2 memerlukan 11 arsitektur × 3 cutoff × 3 seed = **99 pelatihan awal** jika semua kombinasi dijalankan. Perhitungan ini belum mencakup baseline, O1 (SAGEConv di semua relasi)–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil), kondisi atribut tambahan, tuning, ablation, sensitivitas, atau regresi. Jika anggaran terbatas, tim dapat menyaring kandidat pada cutoff 20% dengan data validasi, lalu menguji kandidat terpilih pada 10/20/30%. Catat anggaran dan kombinasi yang benar-benar dijalankan.

Untuk setiap pelatihan, simpan hipotesis, konfigurasi pembanding, komponen yang diubah dan dipertahankan, hash split, skema fitur, waktu prediksi, seed, lingkungan, perangkat keras, jumlah parameter, waktu proses, checkpoint, hasil, dan keputusan. Catat juga percobaan yang gagal. Pasangkan seed, populasi, dan cutoff antarvarian. Tiga seed mengukur variasi pelatihan pada data yang sama. Jika memakai bootstrap untuk interval, ambil sampel ulang per mahasiswa dan jelaskan ketergantungan pada periode atau modul.

### 8.4 Baseline dan ablation

Ablation yang dijalankan dibatasi pada cutoff 20% untuk R5 dan R6. Tabel di bawah mencatat opsi rancangan awal. Justifikasi arsitektur dan operator serta rujukan publikasi tersedia di [README](README.md#dasar-pemilihan-metodologi).

Pada cutoff 20%, kami sudah mengevaluasi Logistic Regression, XGBoost, dan MLP tanpa hubungan graf. Prediksi kelas mayoritas dari data latih masih termasuk dalam rancangan eksperimen. Gunakan pendaftaran, cutoff, dan aturan waktu yang sama dengan GNN. Jika tetangga memberi GNN informasi tambahan, catat informasi itu dan siapkan pembanding dengan ringkasan yang setara. Untuk baseline deterministik, laporkan satu hasil tanpa memberi kesan ada variasi pelatihan antarseed.

| Ablation / perbandingan                | Apa yang diubah                                                                                                                                                                                                        |
| -------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Reverse edges                          | Hilangkan seluruh rev_R1–rev_R13; tetap dukung node tanpa incoming message                                                                                                                                             |
| Profil                                 | Hilangkan R8–R10 dan reverse/node terkait, serta salinan kategori profil pada busur pendaftaran jika ada                                                                                                               |
| R5                                     | Hilangkan akses dan reverse                                                                                                                                                                                            |
| R6                                     | Hilangkan pengumpulan dan reverse                                                                                                                                                                                      |
| R5+R6                                  | Hilangkan keduanya sebagai varian tambahan                                                                                                                                                                             |
| Jalur interaksi vs informasi interaksi | Pertahankan ringkasan pada busur pendaftaran saat menghapus R5/R6 untuk menguji jalur graf saja. Untuk menguji model tanpa informasi interaksi tersebut, hapus juga ringkasan dan fitur turunannya pada busur tersebut |
| Atribut interaksi                      | Uji penghapusan atribut busur R5/R6 dan ringkasan interaksi pada busur `Enrollment`, masing-masing lalu bersama-sama. Periksa mask dan fitur turunan                                                                   |
| Uniform operator                       | O1/O2 vs O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain), pada kontrol input dan kapasitas yang dilaporkan                                                                                                                                                          |
| Nilai / metadata jadwal                | Strict vs score-aware, serta jadwal dihilangkan jika perlu                                                                                                                                                             |
| Single-task / multitask                | Populasi klasifikasi/input sama; tambahan loss regresi saja dengan query bebas future-submit                                                                                                                           |

Untuk setiap ablation, catat hipotesis, keluarga model, kedalaman, operator, jumlah tipe dan anggota yang tersisa, serta fitur yang aktif. Sebutkan apakah fitur demografi tambahan seperti usia dan gender ikut dikeluarkan ketika menghapus profil. Jika hanya satu komponen berubah, penafsiran hasilnya berlaku untuk konfigurasi pembanding tersebut.

### 8.5 Metrik, pemilihan konfigurasi, dan threshold

| Metrik                                   | Kedudukan                                                                                                                                               |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Average Precision (AP), kelas risiko     | Ukuran utama untuk memilih model pada validasi. Laporkan prevalensi kelas risiko. Gunakan definisi AP, bukan luas kurva PR dengan interpolasi trapesium |
| Recall/Precision/F1 kelas risiko         | Kasus terlewat dan ketepatan peringatan                                                                                                                 |
| Macro F1                                 | Rata-rata F1 kedua kelas. Gunakan untuk memilih threshold pada data validasi                                                                            |
| ROC-AUC, Accuracy                        | Pendukung, tidak menggantikan AP                                                                                                                        |
| Confusion matrix                         | Jumlah benar/salah pada threshold terkunci                                                                                                              |
| MAE, RMSE, R²                            | Untuk regresi. Laporkan cakupan target. Hitung galat pada skala skor 0–100. R² tidak memiliki satuan                                                    |
| Parameter, waktu train/inferensi, memori | Efisiensi; tidak dianggap identik hanya karena hidden dim 64                                                                                            |

Usulan pemilihan satu arsitektur untuk semua cutoff memakai rata-rata dari sembilan AP validasi, yaitu tiga cutoff × tiga seed (`1/9 × Σ_p Σ_s AP_val(C,p,s)`). Laporkan pula AP per cutoff dengan rata-rata dan simpangan baku antarseed. Jika tim memilih model terpisah per cutoff, tetapkan strategi itu sebelum membuka data uji. Tetapkan pula batas selisih yang dianggap kecil dan kapan efisiensi model menjadi penentu. Laporkan percobaan gagal dan AP yang tidak terdefinisi serta pengaruhnya pada perbandingan.

Pilih checkpoint berdasarkan AP validasi. Untuk mengubah skor menjadi kelas, pilih threshold (_threshold_) dengan Macro F1 validasi tertinggi. Jika seri, ambil threshold dengan recall kelas risiko lebih tinggi. Tetapkan cara memecahkan seri yang masih tersisa sebelum evaluasi. Simpan threshold per model, cutoff, dan seed, atau jelaskan cara menggabungkan prediksi validasi untuk memilih satu threshold. AP dihitung langsung dari peringkat skor. Setelah seluruh pilihan terkunci, evaluasi pada data uji. Catat sebagai keterbatasan jika hasil uji pernah dipakai kembali untuk memilih model.

Laporkan ukuran sampel, prevalensi, missingness, modul, dan eligibility setiap split/cutoff. Perubahan prevalensi karena withdrawal bukan peningkatan model dengan sendirinya. Metrik yang membutuhkan dua kelas atau variasi target ditandai tidak terdefinisi ketika syaratnya tidak terpenuhi. Kalibrasi (Brier/reliability), audit kelompok demografi, dan analisis error adalah tambahan yang relevan; prediksi tidak membuktikan sebab risiko atau efektivitas pendampingan.

## 9. Pemeriksaan leakage sebelum hasil dipakai

Kebocoran informasi (_leakage_) terjadi jika model memakai informasi yang baru diketahui setelah waktu prediksi atau jika data uji ikut menentukan model. Simpan hasil setiap pemeriksaan. Jika pemeriksaan gagal, perbaiki sumber masalah atau batasi kesimpulan yang bergantung padanya.

| Pemeriksaan        | Kriteria lulus                                                                                                                                                                                                          |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Target pendaftaran | Setiap busur target memiliki satu label per pendaftaran; salinan balik tidak dihitung sebagai target kedua. `final_result`, `result_4class`, `risk_label`, dan turunannya hanya digunakan untuk supervisi atau evaluasi |
| Withdrawal         | Tanggal/missingness withdrawal hanya untuk eligibility dan audit; tidak ada tanggal future withdrawal di input                                                                                                          |
| Batas event        | Aktivitas/submit pembentuk fitur dan edge tidak melewati as-of target                                                                                                                                                   |
| Node/katalog       | Resource/asesmen/jadwal memenuhi aturan ketersediaan; tidak mengambil seluruh katalog dari masa depan                                                                                                                   |
| Nilai              | Strict tidak memakai skor maupun statistik/availability mask aktual dari data akhir; sensitivitas ditandai asumsi                                                                                                       |
| Banked             | Banked tidak menjadi submit/score input utama; kebijakan pengecualian dan jumlahnya tercatat                                                                                                                            |
| Profil             | Konteks offering dipertahankan dan benar-benar difilter/masking dalam graf; tidak memakai profil terakhir global                                                                                                        |
| Lintas offering    | Seluruh event/metadata sumber memenuhi waktu kalender prediksi offering target                                                                                                                                          |
| Transformasi       | Imputer, scaler, vocabulary, padding policy, dan bobot kelas berasal dari train atau metadata yang sah                                                                                                                  |
| Identitas/split    | Irisan mahasiswa antarsplit kosong, snapshot konsisten, tidak ada edge lintas split                                                                                                                                     |
| Graf/sampler       | Fitting hanya pada graf train; metadata kategori lokal tidak menghubungkan train ke test                                                                                                                                |
| Kematangan label   | Label yang dipakai untuk melatih dan memilih model sudah tersedia pada hari prediksi uji. Catat hasil pemeriksaan tumpang tindih 2013B/2013J                                                                            |
| Query regresi      | Kandidat berasal dari informasi saat cutoff, tanpa seleksi future submit/score; target dan turunannya tertutup                                                                                                          |
| Pemilihan          | Arsitektur, epoch, hyperparameter dan threshold dipilih dengan validation; test tidak dipakai tuning                                                                                                                    |
| Sumber data        | Setiap sampel, fitur, dan label pada eksperimen UAS dapat ditelusuri ke OULAD atau dokumentasi pemetaan modul OULAD                                                                                                     |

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

| Penanggung jawab | Bagian template                                                                                                                                     | Pekerjaan dan serah-terima                                                                                                                                                                     |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Orang 1          | Informasi Umum Proyek: identitas/URL GitHub, Judul, Permasalahan Graf, Revisi?, Pertanyaan penelitian, Deskripsi Rumusan masalah, Tujuan, Referensi | Menulis narasi SIKAT/VINESA, pertanyaan dan tujuan; memilih 4–5 jurnal sesuai ketentuan; memeriksa riwayat kompetisi; menyatukan proposal dan memeriksa isian administratif                    |
| Orang 2          | Informasi Detil Dataset Tabular/Graf: sumber, fitur awal, dan aspek khusus OULAD                                                                    | Menyiapkan catatan sumber tujuh tabel, kamus data, dan hasil EDA. Menyerahkan kunci penggabungan serta temuan kualitas data kepada Orang 3                                                     |
| Orang 3          | Ontologi/Topologi: Jenis simpul/busur, Fitur simpul, Jumlah Fitur, Ilustrasi; Desain dan Alasan pra-proses                                          | Menghasilkan snapshot, fitur, graf, diagram ontologi dan dimensi aktual; menyerahkan tensor serta manifest split/cutoff ke Orang 4                                                             |
| Orang 4          | Rencana Metode: Desain/Alasan MESSAGE, Lapisan/Alasan GNN, Desain/Alasan post-proses, Ilustrasi arsitektur; Langkah Pengerjaan                      | Menghasilkan eksplorasi A/B/C 1–4 layer, O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil), kepala klasifikasi busur, baseline, pelatihan, kontrol atribut, metrik/ablation dan narasi inductive; memeriksa protokol waktu bersama Orang 3 |

Orang 2 dan 3 menyepakati kunci penggabungan serta data yang tersedia pada tiap cutoff. Orang 3 menyerahkan kamus 12 tipe simpul dan 26 tipe busur, manifest fitur dan mask untuk busur pendaftaran dan busur R5/R6, konteks profil, serta ukuran tensor. Orang 4 mencocokkannya dengan masukan operator dan menyimpan konfigurasi serta log pembanding.

Orang 3 dan 4 bersama-sama memeriksa waktu ketersediaan label, tanggal prediksi lintas penyelenggaraan, dan pembentukan kandidat regresi. Orang 1 mencantumkan Edge Classification dan meminta konfirmasi Pak Ibnu untuk R09, memasukkan satu pertanyaan payung ke template, dan mencocokkan kesimpulan dengan hasil eksperimen. Semua anggota menyimpan bukti kontribusinya.

## 11. Jadwal dan kriteria penerimaan

### 11.1 Jadwal pengumpulan dan revisi

| Tahap         | Mode     | Pengumpulan             | Revisi                  |
| ------------- | -------- | ----------------------- | ----------------------- |
| Proposal      | Luring   | **2–3 Desember 2026**   | **9–10 Desember 2026**  |
| Kemajuan      | Asinkron | **9–10 Desember 2026**  | **16–17 Desember 2026** |
| Laporan Akhir | Luring   | **16–17 Desember 2026** | Tidak dicantumkan       |

## 13. Referensi

### 13.1 Kandidat jurnal untuk proposal

Daftar ini merupakan bahan awal. Tim tetap perlu membaca paper dan menulis gap penelitian. Daftar berikut adalah rujukan tambahan. Proposal terbaru memilih lima jurnal Albreiki, Azizi, Huang, Mubarak, dan Yang; paper OULAD 2017 menjadi atribusi tambahan.

| Judul dan publikasi                                                                                                                                                                     | DOI                                                                          | Pemakaian awal                                              |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------- |
| Wu et al. _A Comprehensive Survey on Graph Neural Networks_. IEEE Transactions on Neural Networks and Learning Systems, 32(1), 4–24, 2021; online 2020. IEEE.                           | [10.1109/TNNLS.2020.2978386](https://doi.org/10.1109/TNNLS.2020.2978386)     | Dasar desain dan evaluasi GNN                               |
| Zhou et al. _Graph neural networks: A review of methods and applications_. AI Open, 1, 57–81, tahun volume 2020; daring 2021. Elsevier/KeAi.                                            | [10.1016/j.aiopen.2021.01.001](https://doi.org/10.1016/j.aiopen.2021.01.001) | Komponen model dan message passing                          |
| Khosravi et al. _Explainable Artificial Intelligence in education_. Computers and Education: Artificial Intelligence, 3, 100074, 2022. Elsevier.                                        | [10.1016/j.caeai.2022.100074](https://doi.org/10.1016/j.caeai.2022.100074)   | Penjelasan prediksi dalam konteks pendidikan                |
| Azizi et al. _Visibility graph analysis for educational data: potentials and a case study of predicting at-risk online students_. Scientific Reports, 15, 32036, 2025. Springer Nature. | [10.1038/s41598-025-17760-1](https://doi.org/10.1038/s41598-025-17760-1)     | Penelitian graf pada pendidikan/OULAD dengan metode berbeda |

Metadata dapat ditelusuri pada [IEEE](https://xplorestaging.ieee.org/document/9046288/media), [AI Open](https://www.sciencedirect.com/science/article/pii/S2666651021000012), serta tautan DOI di tabel. Angka performa paper lain tidak langsung dibandingkan jika label, split, dan cutoff berbeda.

Kuzilek, Hlosta, dan Zdrahal mendeskripsikan OULAD dalam _Open University Learning Analytics dataset_ (Scientific Data, 2017). Artikel ini menjadi atribusi dataset di luar empat sampai lima jurnal wajib. [DOI](https://doi.org/10.1038/sdata.2017.171) dan [Naskah lengkap](https://pmc.ncbi.nlm.nih.gov/articles/PMC5704676/).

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

- OULAD menyediakan tujuh tabel dan penjelasan tiap kolom. [Dataset OULAD](https://research.stem.open.ac.uk/ouanalyse/dataset/) dan [Kamus data](https://research.stem.open.ac.uk/ouanalyse/open-dataset-more/).
- Untuk latar belakang UNESA, lihat [peluncuran SIKAT](https://www.unesa.ac.id/unesa-luncurkan-sikat-punya-fungsi-early-warning-system-untuk-deteksi-dini-hambatan-studi-mahasiswa), [VINESA](https://unesa.ac.id/tingkatkan-kualitas-pembelajaran-daring-dan-dorong-pemeringkatan-kampus-unesa-adakan-workshop-optimalisasi-pembelajaran-melalui-vinesa/), dan [layanan e-learning](https://www.unesa.ac.id/page/id/e-learning).

Tim menggunakan panduan desain eksperimen, GNN, dan pemeriksaan referensi saat menyusun rancangan. Catat penggunaan AI pada formulir UAS. Rujukan perangkat pendukung adalah Kassis, Agarwal, He, Patel, dan Brueckner (2026), _Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents_. [DOI 10.48550/arXiv.2609.00065](https://doi.org/10.48550/arXiv.2609.00065).

## 14. Pekerjaan yang masih terbuka

| Pekerjaan                         | Tindak lanjut                                                                          |
| --------------------------------- | -------------------------------------------------------------------------------------- |
| Ketersediaan label lintas periode | Pertahankan batas klaim retrospektif sampai waktu ketersediaan label dapat dibuktikan. |
| Reproduksi                        | Catat hasil eksekusi ulang anggota lain, versi lingkungan, dan selisih yang ditemukan. |
| Penyerahan akhir                  | Simpan laporan, presentasi, formulir AI, dan bukti pengumpulan sesuai ketentuan.       |

## 15. Perubahan dari rancangan awal

Perbandingan berikut menjelaskan mengapa notebook EDA lama, proposal awal, dan rancangan saat ini menyebut model serta cutoff yang berbeda.

| Temuan lama                                                                            | Perbaikan                                                                                                                                                                                     |
| -------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Rancangan sebelumnya memakai simpul Pendaftaran untuk Node Prediction                  | Pilihan terbaru adalah Edge Classification pada busur Enrollment. Fitur dan label mengikuti kunci pendaftaran                                                                                 |
| README awal menetapkan dua lapisan GraphSAGE. Proposal awal menetapkan dua lapisan HGT | Bandingkan A/B/C pada kedalaman 1–4. C1 (HeteroConv satu lapis diikuti HGT  lapis) sama dengan B1 (HeteroConv satu lapis) sehingga ada 11 konfigurasi unik                                                                                                       |
| README awal memakai hari 28/56/84. Proposal sudah memakai persentase durasi            | Gunakan 10/20/30% untuk eksperimen utama. Simpan hasil hari tetap sebagai EDA lama                                                                                                            |
| Rancangan awal memakai 12 komponen pendaftaran                                         | Usulan baru memuat 19 komponen dasar sebelum tambahan dan mask. R5 memiliki lima atribut dasar dan R6 memiliki empat                                                                          |
| Waktu ketersediaan skor belum dirinci                                                  | Analisis utama menutup skor dengan waktu rilis tak diketahui. Sensitivitas memakai asumsi rilis eksplisit. Simpan skor mentah, urutan, rata-rata tertimbang teramati, dan cakupan bobot       |
| Profil kategori bersifat opsional                                                      | Skema inti mencakup tipe profil, jenis asesmen dan sumber belajar, serta bidang keilmuan. Profil mengikuti pendaftaran dan hari prediksi                                                      |
| HGT disebut opsi lanjutan                                                              | HGT, HeteroConv, hybrid dibandingkan dengan kontrol input atribut; O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil) dan cakupan O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil) eksplisit                                                                                             |
| Evaluasi dan penghapusan komponen terbatas                                             | Pilih model dengan AP validasi. Pilih threshold dengan Macro F1, lalu recall jika seri. Rencana penuh mencakup tiga seed dan 99 pelatihan arsitektur awal. Rincian ablation ada di bagian 8.4 |
| Pembagian periode awal belum menjelaskan kapan label tersedia                          | Periksa tumpang tindih 2013B/2013J, waktu ketersediaan label, pemisahan mahasiswa, dan tanggal prediksi tiap penyelenggaraan sebelum menetapkan split                                         |

## 16. Lampiran

### 16.1 Edge Classification dengan GNN Design Exploration

Diagram ini merangkum pelatihan EduGuard pada cutoff 20%. Graf heterogen memiliki 12 tipe node, 13 relasi maju, dan 13 relasi balik. Targetnya adalah edge `Enrollment` (R1) dari `Student` ke `ModulePresentation`. Label 0 mencakup Pass dan Distinction, sedangkan label 1 mencakup Fail dan Withdrawn.

```mermaid
flowchart TB
    G["Graf heterogen pada cutoff 20%"] --> P["Proyeksi fitur tiap tipe node ke 64 dimensi"]
    P --> A["HGT"]
    P --> B["HeteroConv"]
    P --> C["HeteroConv lalu HGT"]
    A --> H["Embedding Student dan ModulePresentation"]
    B --> H
    C --> H
    H --> D["Gabungkan embedding dan fitur edge Enrollment"]
    F["Fitur pendaftaran pada R1"] --> D
    D --> M["Decoder MLP: 64, 32, lalu 2 logit"]
    M --> S["Softmax: probabilitas kelas risiko"]
```

Kami membandingkan HGT dan HeteroConv dengan satu sampai empat lapis, serta model gabungan dengan dua sampai empat lapis. Setelah perbandingan awal dengan O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain), kami menguji operator O0 sampai O7 pada HeteroConv tiga lapis (B3 (HeteroConv tiga lapis)). Ada 18 konfigurasi unik, masing-masing dilatih dengan seed 42, 123, dan 2026.

**B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) yang terpilih.** Encoder memakai tiga lapis HeteroConv. R1 dan relasi baliknya memakai GATv2Conv pada ketiga lapis. R5 dan arah baliknya memakai GATv2Conv pada lapis pertama lalu TransformerConv pada dua lapis berikutnya. R6 dan arah baliknya memakai TransformerConv, sementara relasi lain memakai SAGEConv. HeteroConv mengambil rata-rata keluaran operator yang menuju tipe node yang sama. Pada eksperimen ini, fitur edge R1 masuk ke decoder.

**Caption untuk laporan.** Arsitektur pelatihan EduGuard untuk klasifikasi edge Enrollment pada cutoff 20%. Encoder menyusun embedding Student dan ModulePresentation, lalu decoder menggabungkannya dengan fitur pendaftaran untuk menghasilkan probabilitas risiko.

### 16.2 Workflow Training Data EduGuard

![Alur pelatihan dan pemilihan model EduGuard](outputs/figures/workflow_training_eduguard.png)

Setiap konfigurasi dilatih dengan seed 42, 123, dan 2026 pada pembagian data yang sama (latih 2013B dan validasi 2013J). Kami menggunakan rata-rata AP untuk membandingkan konfigurasi dan simpangan baku sampel untuk merangkum variasi antar-seed.

1. **Arsitektur dan kedalaman.** Tahap pertama membandingkan A1 sampai A4 (HGT), B1 sampai B4 (HeteroConv O0), dan C2 sampai C4 (HeteroConv O0 dilanjutkan HGT). HeteroConv tiga lapis dengan susunan operator acuan memperoleh rata-rata AP validasi tertinggi dari 11 konfigurasi.
2. **Eksperimen operator per relasi.** Pada HeteroConv tiga lapis, kami membandingkan SAGEConv (GraphSAGE), TransformerConv, dan GATv2Conv sebagai operator pesan. Dua varian memakai operator yang sama di semua relasi. Varian lainnya mengubah operator pada Enrollment, akses materi, pengumpulan asesmen, atau relasi struktur dan profil. Kami memakai kembali konfigurasi acuan dan melatih tujuh varian baru sebanyak 21 kali. Rincian tiap varian ada di [tabel operator README](README.md#rancangan-eksperimen).
3. **Pemilihan model dan evaluasi.** AP validasi menentukan checkpoint terbaik pada tiap seed dan rata-ratanya menentukan peringkat konfigurasi. HeteroConv tiga lapis dengan GATv2Conv pada Enrollment (R1) dan edge baliknya terpilih dengan AP validasi 0,6550 ± 0,0013. Pada model ini, akses materi memakai GATv2Conv di lapis pertama dan TransformerConv di dua lapis berikutnya. Pengumpulan asesmen memakai TransformerConv, sedangkan relasi lain memakai SAGEConv. Checkpoint dan threshold tiap seed dikunci sebelum evaluasi pada data uji 2014J.

Pada tiap epoch, satu batch memuat seluruh graf latih. Optimizer Adam memakai laju belajar 0,001 dan weight decay 0,0001. Loss yang digunakan adalah cross-entropy dengan bobot kelas dari data latih. Pelatihan berjalan maksimal 200 epoch dan berhenti jika AP validasi tidak membaik selama 20 epoch. Jika beberapa threshold menghasilkan Macro-F1 yang sama, kami memilih yang memiliki recall kelas risiko lebih tinggi, lalu threshold lebih tinggi jika masih seri.

Checkpoint dan threshold HeteroConv tiga lapis terpilih yang dipakai pada evaluasi uji:

| Seed | Epoch terbaik | AP validasi | Threshold |
| ---: | ---: | ---: | ---: |
| 42 | 88 | 0,655350 | 0,449528 |
| 123 | 87 | 0,653521 | 0,524535 |
| 2026 | 115 | 0,656009 | 0,621870 |

Pada 8.149 pendaftaran uji, HeteroConv tiga lapis terpilih memperoleh AP 0,6590 ± 0,0020 dari tiga seed. AP ketiga model tabular tercantum pada tabel hasil uji di bagian Status proyek.

**Caption untuk laporan.** Workflow Training Data EduGuard pada cutoff 20%. Checkpoint dipilih berdasarkan AP validasi. Classification threshold ditentukan dari validasi dan dikunci sebelum evaluasi pada data uji.

[Notebook 04: prosedur pelatihan](notebooks/04_HGT_1L.ipynb), [Notebook 20: arsitektur B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya)](notebooks/20_HeteroConv-O6_3L.ipynb), [Notebook 22: rekap validasi](notebooks/22_Evaluasi_Operator_HeteroConv.ipynb) dan [Notebook 23: evaluasi uji](notebooks/23_Evaluasi_Cutoff20.ipynb)
