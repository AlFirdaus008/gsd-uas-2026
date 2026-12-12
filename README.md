# EduGuard: Deteksi Dini Risiko Kegagalan Akademik Mahasiswa Menggunakan Heterogeneous Graph Neural Network sebagai Prototipe Pendukung Early Warning System UNESA

![Graf satu pendaftaran BBB 2013B dengan edge maju dan edge balik](outputs/ena/contoh_graf_pendaftaran_BBB_2013B.png)

EduGuard adalah proyek Ujian Akhir Semester (UAS) mata kuliah Graf Sains Data, Program Studi S1 Sains Data, Universitas Negeri Surabaya (UNESA). Prototipe ini memperkirakan risiko mahasiswa gagal atau mengundurkan diri dari mata kuliah yang masih diikutinya pada hari prediksi.

Kami menggunakan Open University Learning Analytics Dataset (OULAD). Riwayat akses materi dan pengumpulan tugas hingga hari prediksi digunakan untuk membentuk graf. Model memberi skor risiko pada setiap pendaftaran, yang diwakili oleh edge `Enrollment` (R1) dari `Student` ke `ModulePresentation`. Kelas berisiko mencakup `Fail` dan `Withdrawn`.

Kami membandingkan model graf dengan tiga model tabular yang memakai fitur per pendaftaran: Logistic Regression, XGBoost, dan Multilayer Perceptron (MLP).

[Proposal UAS](docs/GSD-Proposal.docx) | [Project Overview](PROJECT_OVERVIEW.md)

Perbandingan ini berangkat dari pertanyaan penelitian utama berikut.

> Seberapa baik GNN heterogen mendeteksi risiko gagal atau mengundurkan diri dari mata kuliah dibandingkan model tabular ketika keduanya menggunakan data yang tersedia pada awal perkuliahan?

Kami membaginya menjadi empat subpertanyaan.

- **RQ1** Seberapa baik GNN mendeteksi kelas risiko dibandingkan model tabular?
- **RQ2** Bagaimana pilihan operator per relasi memengaruhi prediksi?
- **RQ3** Bagaimana jumlah dan susunan lapisan memengaruhi prediksi?
- **RQ4** Apakah tugas tambahan memprediksi skor asesmen memperbaiki klasifikasi risiko?

## Dasar Pemilihan Metodologi

### Graf dan Baseline

Kami memprediksi risiko gagal atau mengundurkan diri pada satu pendaftaran. Mahasiswa yang mengambil dua mata kuliah bisa memiliki dua hasil berbeda, sehingga label melekat pada edge Enrollment (R1) dari Student ke ModulePresentation. Graf mempertahankan hubungan dengan materi, asesmen, dan profil dari OULAD. Logistic Regression menguji pembanding linear, XGBoost menguji pohon berpenguat, dan MLP menguji jaringan saraf tabular. Ketiganya membantu mengukur nilai tambah hubungan antarnode dibandingkan fitur per pendaftaran. [Kuzilek dkk., 2017, Scientific Data](https://doi.org/10.1038/sdata.2017.171) dan [Wang dkk., 2023, IEEE Transactions on Big Data](https://doi.org/10.1109/TBDATA.2022.3177455)

### Arsitektur dan Kedalaman

| Arsitektur          | Pertanyaan yang diuji                                                                                             |                                                                                                                                           AP validasi terbaik pada tahap arsitektur |
| ------------------- | ----------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: |
| HGT                 | Apakah attention yang membedakan tipe node dan relasi membantu menyusun representasi pendaftaran?                 |                                                                                                                                                          A2 (HGT dua lapis), 0,6233 |
| HeteroConv          | Apakah model dengan operator yang bisa diatur per relasi memberi hasil lebih baik?                                |                       B3-O0 (HeteroConv tiga lapis dengan TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain), 0,6382 |
| HeteroConv lalu HGT | Apakah HGT memperbaiki representasi setelah satu lapis awal mengolah tiap relasi dengan operator yang ditetapkan? | C3-O0 (HeteroConv satu lapis diikuti HGT dua lapis dengan TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain), 0,6329 |

HGT mengikuti attention heterogen Hu dkk. HeteroConv menjadi wadah untuk menjalankan dan menggabungkan operator per relasi. Susunan HeteroConv lalu HGT adalah konfigurasi yang kami uji di EduGuard. Kami menyaring arsitektur dan kedalaman pada cutoff 20%, lalu menguji pilihan operator pada HeteroConv tiga lapis. Dengan cara ini, kedalaman tetap sama ketika operator dibandingkan. [Hu dkk., 2020, The Web Conference](https://doi.org/10.1145/3366423.3380027), [You dkk., 2020, NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2020/hash/c5c3d4fe6b2cc463c7d7ecba17cc9de7-Abstract.html) dan [Hasil validasi](outputs/experiments/cutoff_20_b3_rekap_operator/metrik_validasi_lengkap.csv)

GCN atau GAT pada graf yang diratakan akan menguji perlakuan tipe relasi yang berbeda. R-GCN dapat mempertahankan tipe relasi, sedangkan HAN dapat menguji lintasan bertipe. Keduanya berada di luar cakupan eksperimen agar perbandingan berfokus pada kedalaman, attention heterogen, dan operator per relasi. Peringkat di atas berlaku untuk kandidat yang diuji pada OULAD. [Wang dkk., 2023](https://doi.org/10.1109/TBDATA.2022.3177455) dan [Wu dkk., 2021, IEEE TNNLS](https://doi.org/10.1109/TNNLS.2020.2978386)

### Operator per Relasi

SAGEConv merangkum fitur tetangga dengan rata-rata. TransformerConv membobot pesan dengan attention berbasis query dan key. GATv2Conv memungkinkan peringkat tetangga berubah mengikuti node penerima. Mekanisme ini mendasari hipotesis operator per relasi. Pada konfigurasi utama, blok graf membaca struktur dan fitur node, sedangkan fitur pendaftaran R1 masuk ke decoder. [Hamilton dkk., 2017, NeurIPS](https://proceedings.neurips.cc/paper/2017/hash/5dd9db5e-Abstract.html), [Shi dkk., 2021, IJCAI](https://doi.org/10.24963/IJCAI.2021/214) dan [Brody dkk., 2022, ICLR](https://openreview.net/forum?id=F72ximsx7C1)

| Relasi dan edge balik                 | Pertimbangan untuk O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)                                      | Bukti dari validasi                                                                                                                                                                                                             |
| ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| R1, pendaftaran                       | TransformerConv membobot pesan antara mahasiswa dan penyelenggaraan. GATv2Conv diuji karena satu penyelenggaraan menerima pesan dari banyak mahasiswa dengan riwayat berbeda. | O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya) mengganti operator R1 dengan GATv2Conv dan menaikkan AP dari 0,6382 ke 0,6550.                                                                                  |
| R5, akses materi                      | GATv2Conv di lapis awal menguji pembobotan materi sesuai node penerima. TransformerConv di lapis berikutnya membobot pesan dari representasi yang sudah diperbarui.           | TransformerConv di semua lapis (O4, 0,6327) dan GATv2Conv di semua lapis (O5, 0,6368) sama-sama di bawah O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain). |
| R6, pengumpulan asesmen               | TransformerConv memungkinkan pesan dari asesmen yang terhubung mendapat bobot berbeda.                                                                                        | Mengganti operator R6 dengan GATv2Conv (O3) mencapai AP 0,6508. Penghapusan edge R6 diuji terpisah dalam ablation.                                                                                                              |
| R2–R4 dan R7–R13, struktur dan profil | SAGEConv memberi agregasi rata-rata sebagai titik awal untuk konteks modul, periode, katalog, tipe aktivitas, dan profil.                                                     | Penggantian serentak dengan GATv2Conv (O7) menghasilkan AP 0,6191. Hasil ini berlaku untuk kelompok relasi tersebut.                                                                                                            |

O1 (SAGEConv di semua relasi) dan O2 (TransformerConv di semua relasi) menjadi kontrol dengan satu operator untuk semua relasi. SAGEConv seragam memperoleh AP 0,6474 dan TransformerConv seragam memperoleh 0,6428. Keduanya mengungguli O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain). O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya) memperoleh AP tertinggi dari delapan konfigurasi yang kami uji. [Rekap operator per seed](outputs/experiments/cutoff_20_b3_rekap_operator/ringkasan_AP.csv)

### Protokol Evaluasi

Kami memakai fitur yang tersedia sampai cutoff dan mempelajari transformasi dari data latih. Checkpoint dan konfigurasi dipilih dengan AP validasi. Threshold dipilih dengan Macro F1 validasi. AP menilai peringkat risiko di berbagai threshold, sedangkan precision dan recall pada threshold terpilih menunjukkan peringatan yang tepat dan risiko yang terdeteksi. [Saito dan Rehmsmeier, 2015, PLOS ONE](https://doi.org/10.1371/journal.pone.0118432) dan [Project Overview](PROJECT_OVERVIEW.md)

## Rancangan Eksperimen

Pada cutoff 20%, kami membandingkan **3 arsitektur utama** dengan beberapa jumlah lapisan. Angka pada kode menunjukkan jumlah lapisan. Contohnya, B3 berarti HeteroConv tiga lapis.

| Kode    | Arsitektur                            | Jumlah lapisan                           | Konfigurasi |
| ------- | ------------------------------------- | ---------------------------------------- | ----------- |
| A1 - A4 | Heterogeneous Graph Transformer (HGT) | 1 - 4 lapis HGT                          | 4           |
| B1 - B4 | HeteroConv                            | 1 - 4 lapis HeteroConv                   | 4           |
| C2 - C4 | HeteroConv dilanjutkan HGT            | 1 lapis HeteroConv, lalu 1 - 3 lapis HGT | 3           |

Perbandingan awal mencakup **11 konfigurasi**. HeteroConv pada keluarga B dan C memakai O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain). Setelah B3 (HeteroConv tiga lapis) memperoleh AP validasi tertinggi pada tahap awal, kami memakai tiga lapis HeteroConv yang sama untuk menguji **8 konfigurasi operator**, dari O0 sampai O7. Konfigurasi ini menyusun **3 jenis operator**, yaitu `SAGEConv`, `TransformerConv`, dan `GATv2Conv`.

| Kode | Pengaturan operator pada B3 (HeteroConv tiga lapis)                                                                                                                                     |
| ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| O0   | `TransformerConv` untuk pendaftaran (R1) dan pengumpulan asesmen (R6). Untuk akses materi (R5), `GATv2Conv` pada lapis pertama, lalu `TransformerConv`. Relasi lain memakai `SAGEConv`. |
| O1   | `SAGEConv` untuk semua relasi.                                                                                                                                                          |
| O2   | `TransformerConv` untuk semua relasi.                                                                                                                                                   |
| O3   | O0 dengan `GATv2Conv` pada R6 di semua lapis.                                                                                                                                           |
| O4   | O0 dengan `TransformerConv` pada R5 di semua lapis.                                                                                                                                     |
| O5   | O0 dengan `GATv2Conv` pada R5 di semua lapis.                                                                                                                                           |
| O6   | O0 dengan `GATv2Conv` pada R1 di semua lapis.                                                                                                                                           |
| O7   | O0 dengan `GATv2Conv` pada 10 relasi struktur dan profil di semua lapis.                                                                                                                |

Pengaturan berlaku juga pada edge balik tiap relasi. B3-O0 (HeteroConv tiga lapis dengan TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain) dipakai di kedua tahap, sehingga totalnya **18 konfigurasi GNN**. Masing-masing dijalankan dengan seed 42, 123, dan 2026, sehingga ada **54 pelatihan GNN**.

## Hasil Cutoff 20%

B3 (HeteroConv tiga lapis)–O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain) meraih AP validasi rata-rata **0,6382** pada perbandingan awal arsitektur dan kedalaman. Setelah O0 (TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil) dibandingkan pada HeteroConv tiga lapis, **B3 (HeteroConv tiga lapis)–O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya)** terpilih dengan AP validasi **0,6550**. O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya) memakai GATv2Conv pada relasi Enrollment dan arah baliknya di ketiga lapisan. [Rekap validasi](outputs/experiments/cutoff_20_b3_rekap_operator/ringkasan_AP.csv)

| Metrik uji             | B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) | Logistic Regression |         XGBoost |     MLP Tabular |
| ---------------------- | -------------------------------------------------------------------------------: | ------------------: | --------------: | --------------: |
| Average Precision (AP) |                                                                  0,6590 ± 0,0020 |              0,6205 | 0,6046 ± 0,0027 | 0,6226 ± 0,0024 |
| ROC AUC                |                                                                           0,7470 |              0,7154 |          0,6960 |          0,7169 |
| Accuracy               |                                                                           0,6989 |              0,6618 |          0,6717 |          0,6693 |
| Macro F1               |                                                                           0,6822 |              0,6474 |          0,6387 |          0,6518 |
| Precision kelas risiko |                                                                           0,5908 |              0,5412 |          0,5697 |          0,5539 |
| Recall kelas risiko    |                                                                           0,6290 |              0,6156 |          0,4963 |          0,5982 |

![Grafik batang enam metrik uji untuk empat model pada cutoff 20%](outputs/figures/metrik_uji_cutoff_20.svg)

## Perbandingan Cutoff

| Cutoff | Pendaftaran uji | AP B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) | Baseline tabular terbaik | AP baseline | Selisih AP (poin persentase) |
| ------ | --------------: | ----------------------------------------------------------------------------------: | ------------------------ | ----------: | ---------------------------: |
| 10%    |           8.403 |                                                                     0,5828 ± 0,0025 | Logistic Regression      |      0,5848 |                        -0,19 |
| 20%    |           8.149 |                                                                     0,6590 ± 0,0020 | MLP Tabular              |      0,6226 |                        +3,64 |
| 30%    |           7.853 |                                                                     0,6902 ± 0,0029 | Logistic Regression      |      0,6515 |                        +3,87 |

![Grafik AP empat model pada cutoff 10%, 20%, dan 30%](outputs/experiments/perbandingan_cutoff/ap_antar_cutoff.png)

Logistic Regression memperoleh AP tertinggi pada cutoff 10%. B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) memperoleh AP tertinggi pada cutoff 20% dan 30%. Setiap cutoff mencakup pendaftaran yang masih aktif pada hari prediksi, sehingga jumlah pendaftaran uji berbeda. [Perbandingan Cutoff](notebooks/26_Perbandingan_Cutoff.ipynb) | [Rekapitulasi Metrik Evaluasi](outputs/experiments/perbandingan_cutoff/ringkasan_metrik.csv)

## Ablation pada Cutoff 20%

B3-O6 lengkap (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) dan tiga varian penghapusan edge diuji pada cutoff 20%. Penghapusan mencakup arah balik, dengan fitur dan label Enrollment (R1) tetap tersedia.

| Varian                                                                                   | AP uji (rata-rata ± SD) | Selisih AP (poin persentase) |
| ---------------------------------------------------------------------------------------- | ----------------------: | ---------------------------: |
| B3-O6 lengkap (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) |         0,6593 ± 0,0016 |                         0,00 |
| Tanpa R5                                                                                 |         0,6493 ± 0,0137 |                        −0,99 |
| Tanpa R6                                                                                 |         0,6685 ± 0,0039 |                        +0,93 |
| Tanpa R5 dan R6                                                                          |         0,6560 ± 0,0199 |                        −0,33 |

AP tanpa R6 naik pada ketiga seed. Pada seed 123, jumlah kasus risiko yang terdeteksi bertambah 160 dan peringatan keliru bertambah 268. Pada seed 42 dan 2026, jumlah kasus risiko yang terdeteksi masing-masing turun 75 dan 23. Ringkasan pengumpulan asesmen tetap tersedia pada R1. Ablation ini mencerminkan cutoff 20%. [Notebook 27](notebooks/27_Ablation_Study.ipynb), [Notebook 28](notebooks/28_Perbandingan_Deteksi_Risiko.ipynb) dan [Rekap ablation](outputs/experiments/cutoff_20_ablation/ringkasan_uji.csv)

## Notebook

| File                                                                                         | Kode eksperimen                                                                                                                                     | HeteroConv | HGT |                               Operator                                | Isi                                                                   |
| -------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | :--------: | :-: | :-------------------------------------------------------------------: | --------------------------------------------------------------------- |
| [01_EduGuard_EDA_dan_Preprocessing.ipynb](notebooks/01_EduGuard_EDA_dan_Preprocessing.ipynb) | -                                                                                                                                                   |     -      |  -  |                                   -                                   | EDA dan preprocessing OULAD                                           |
| [02_EduGuard_Konstruksi_Graf.ipynb](notebooks/02_EduGuard_Konstruksi_Graf.ipynb)             | -                                                                                                                                                   |     -      |  -  |                                   -                                   | Konstruksi graf heterogen dan analisis jaringan (ENA)                 |
| [03_EduGuard_Baseline_Tabular.ipynb](notebooks/03_EduGuard_Baseline_Tabular.ipynb)           | -                                                                                                                                                   |     -      |  -  |                                   -                                   | Baseline Logistic Regression, XGBoost, dan MLP                        |
| [04_HGT_1L.ipynb](notebooks/04_HGT_1L.ipynb)                                                 | A1 (HGT satu lapis)                                                                                                                                 |     -      |  ✓  |                                   -                                   | -                                                                     |
| [05_HGT_2L.ipynb](notebooks/05_HGT_2L.ipynb)                                                 | A2 (HGT dua lapis)                                                                                                                                  |     -      |  ✓  |                                   -                                   | -                                                                     |
| [06_HGT_3L.ipynb](notebooks/06_HGT_3L.ipynb)                                                 | A3 (HGT tiga lapis)                                                                                                                                 |     -      |  ✓  |                                   -                                   | -                                                                     |
| [07_HGT_4L.ipynb](notebooks/07_HGT_4L.ipynb)                                                 | A4 (HGT empat lapis)                                                                                                                                |     -      |  ✓  |                                   -                                   | -                                                                     |
| [08_HeteroConv-O0_1L.ipynb](notebooks/08_HeteroConv-O0_1L.ipynb)                             | B1 (HeteroConv satu lapis dengan TransformerConv pada R1 dan R6, GATv2Conv pada R5, serta SAGEConv pada relasi lain)                                |     ✓      |  -  |                                  O0                                   | -                                                                     |
| [09_HeteroConv-O0_2L.ipynb](notebooks/09_HeteroConv-O0_2L.ipynb)                             | B2 (HeteroConv dua lapis dengan TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)   |     ✓      |  -  |                                  O0                                   | -                                                                     |
| [10_HeteroConv-O0_3L.ipynb](notebooks/10_HeteroConv-O0_3L.ipynb)                             | B3 (HeteroConv tiga lapis dengan TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain)  |     ✓      |  -  |                                  O0                                   | -                                                                     |
| [11_HeteroConv-O0_4L.ipynb](notebooks/11_HeteroConv-O0_4L.ipynb)                             | B4 (HeteroConv empat lapis dengan TransformerConv pada R1 dan R6, kombinasi GATv2Conv dan TransformerConv pada R5, serta SAGEConv pada relasi lain) |     ✓      |  -  |                                  O0                                   | -                                                                     |
| [12_HeteroConv-O0_1L-HGT_1L.ipynb](notebooks/12_HeteroConv-O0_1L-HGT_1L.ipynb)               | C2 (HeteroConv satu lapis diikuti HGT satu lapis dengan TransformerConv pada R1 dan R6, GATv2Conv pada R5, serta SAGEConv pada relasi lain)         |     ✓      |  ✓  |                                  O0                                   | -                                                                     |
| [13_HeteroConv-O0_1L-HGT_2L.ipynb](notebooks/13_HeteroConv-O0_1L-HGT_2L.ipynb)               | C3 (HeteroConv satu lapis diikuti HGT dua lapis dengan TransformerConv pada R1 dan R6, GATv2Conv pada R5, serta SAGEConv pada relasi lain)          |     ✓      |  ✓  |                                  O0                                   | -                                                                     |
| [14_HeteroConv-O0_1L-HGT_3L.ipynb](notebooks/14_HeteroConv-O0_1L-HGT_3L.ipynb)               | C4 (HeteroConv satu lapis diikuti HGT tiga lapis dengan TransformerConv pada R1 dan R6, GATv2Conv pada R5, serta SAGEConv pada relasi lain)         |     ✓      |  ✓  |                                  O0                                   | -                                                                     |
| [15_HeteroConv-O1_3L.ipynb](notebooks/15_HeteroConv-O1_3L.ipynb)                             | B3 (HeteroConv tiga lapis)–O1 (SAGEConv di semua relasi)                                                                                            |     ✓      |  -  |                     O1 (SAGEConv di semua relasi)                     | -                                                                     |
| [16_HeteroConv-O2_3L.ipynb](notebooks/16_HeteroConv-O2_3L.ipynb)                             | B3 (HeteroConv tiga lapis)–O2 (TransformerConv di semua relasi)                                                                                     |     ✓      |  -  |                 O2 (TransformerConv di semua relasi)                  | -                                                                     |
| [17_HeteroConv-O3_3L.ipynb](notebooks/17_HeteroConv-O3_3L.ipynb)                             | B3 (HeteroConv tiga lapis)–O3 (GATv2Conv di semua lapis pada relasi pengumpulan asesmen)                                                            |     ✓      |  -  |     O3 (GATv2Conv di semua lapis pada relasi pengumpulan asesmen)     | -                                                                     |
| [18_HeteroConv-O4_3L.ipynb](notebooks/18_HeteroConv-O4_3L.ipynb)                             | B3 (HeteroConv tiga lapis)–O4 (TransformerConv di semua lapis pada relasi akses materi)                                                             |     ✓      |  -  |     O4 (TransformerConv di semua lapis pada relasi akses materi)      | -                                                                     |
| [19_HeteroConv-O5_3L.ipynb](notebooks/19_HeteroConv-O5_3L.ipynb)                             | B3 (HeteroConv tiga lapis)–O5 (GATv2Conv di semua lapis pada relasi akses materi)                                                                   |     ✓      |  -  |        O5 (GATv2Conv di semua lapis pada relasi akses materi)         | -                                                                     |
| [20_HeteroConv-O6_3L.ipynb](notebooks/20_HeteroConv-O6_3L.ipynb)                             | B3 (HeteroConv tiga lapis)–O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya)                                                          |     ✓      |  -  |    O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya)    | -                                                                     |
| [21_HeteroConv-O7_3L.ipynb](notebooks/21_HeteroConv-O7_3L.ipynb)                             | B3 (HeteroConv tiga lapis)–O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil)                                                    |     ✓      |  -  | O7 (GATv2Conv di semua lapis pada sepuluh relasi struktur dan profil) | -                                                                     |
| [22_Evaluasi_Operator_HeteroConv.ipynb](notebooks/22_Evaluasi_Operator_HeteroConv.ipynb)     | -                                                                                                                                                   |     -      |  -  |                                   -                                   | Rekap validasi dan pemilihan konfigurasi B3 (HeteroConv tiga lapis)   |
| [23_Evaluasi_Cutoff20.ipynb](notebooks/23_Evaluasi_Cutoff20.ipynb)                           | -                                                                                                                                                   |     -      |  -  |                                   -                                   | Evaluasi uji cutoff 20%                                               |
| [24_Evaluasi_Cutoff10.ipynb](notebooks/24_Evaluasi_Cutoff10.ipynb)                           | B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya)                                                                    |     ✓      |  -  |    O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya)    | Evaluasi GNN dan tiga baseline tabular pada cutoff 10%                |
| [25_Evaluasi_Cutoff30.ipynb](notebooks/25_Evaluasi_Cutoff30.ipynb)                           | B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya)                                                                    |     ✓      |  -  |    O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya)    | Evaluasi GNN dan tiga baseline tabular pada cutoff 30%                |
| [26_Perbandingan_Cutoff.ipynb](notebooks/26_Perbandingan_Cutoff.ipynb)                       | -                                                                                                                                                   |     -      |  -  |                                   -                                   | Perbandingan metrik uji pada cutoff 10%, 20%, dan 30%                 |
| [27_Ablation_Study.ipynb](notebooks/27_Ablation_Study.ipynb)                                 | B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya)                                                                    |     ✓      |  -  |    O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya)    | Ablation R5 dan R6 pada cutoff 20%                                    |
| [28_Perbandingan_Deteksi_Risiko.ipynb](notebooks/28_Perbandingan_Deteksi_Risiko.ipynb)       | B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya)                                                                    |     ✓      |  -  |    O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya)    | Perbandingan graf lengkap dan varian tanpa relasi pengumpulan asesmen |

## Urutan menjalankan

| Tahap                       | Nomor notebook                                       |
| --------------------------- | ---------------------------------------------------- |
| Data, graf, dan baseline    | 01 → 02 → 03                                         |
| Arsitektur dan kedalaman    | 04 → 08 → 12 → 09 → 05 → 10 → 06 → 13 → 11 → 07 → 14 |
| Variasi operator            | 15–21                                                |
| Rekap validasi dan uji      | 22 → 23                                              |
| Evaluasi cutoff 10%         | 24                                                   |
| Evaluasi cutoff 30%         | 25                                                   |
| Perbandingan antar-cutoff   | 26                                                   |
| Ablation study              | 27                                                   |
| Perbandingan deteksi risiko | 28                                                   |

## Kesimpulan dan Pembelajaran

| Nomor | Pertanyaan penelitian                                                                                                                                                                        | Jawaban                                                                                                                                                                                                                       |
| ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Utama | Seberapa baik GNN heterogen mendeteksi risiko gagal atau mengundurkan diri dari mata kuliah dibandingkan model tabular ketika keduanya menggunakan data yang tersedia pada awal perkuliahan? | Pada OULAD, B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) unggul atas ketiga model tabular pada cutoff 20% dan 30%. Pada cutoff 10%, Logistic Regression memperoleh AP tertinggi.          |
| RQ1   | Seberapa baik GNN mendeteksi kelas risiko dibandingkan model tabular?                                                                                                                        | Selisih AP B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) terhadap baseline tabular terbaik adalah −0,19 poin persentase pada cutoff 10%, +3,64 pada 20%, dan +3,87 pada 30%.               |
| RQ2   | Bagaimana pilihan operator per relasi memengaruhi prediksi?                                                                                                                                  | Pada cutoff 20%, B3-O6 (HeteroConv tiga lapis dengan GATv2Conv pada Enrollment dan edge baliknya) mencapai AP validasi 0,6550, dibandingkan 0,6382 pada susunan operator acuan.                                               |
| RQ3   | Bagaimana jumlah dan susunan lapisan memengaruhi prediksi?                                                                                                                                   | Pada perbandingan awal di cutoff 20%, HeteroConv tiga lapis memperoleh AP validasi tertinggi (0,6382), di atas konfigurasi terbaik HGT (0,6233) dan gabungan HeteroConv–HGT (0,6329).                                         |
| RQ4   | Apakah tugas tambahan memprediksi skor asesmen memperbaiki klasifikasi risiko?                                                                                                               | Pertanyaan ini belum diuji. Eksperimen berfokus pada klasifikasi risiko pendaftaran. Ablation R6 menguji penghapusan hubungan ke asesmen, sedangkan pertanyaan ini memerlukan percobaan yang menambahkan tugas prediksi skor. |

Setiap cutoff menilai pendaftaran yang masih aktif pada hari prediksi. Jumlah pendaftaran uji berbeda antar-cutoff.

Kami belajar bahwa pilihan arsitektur, operator, dan keberadaan relasi perlu diuji secara terpisah. O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya) memberi AP validasi tertinggi pada pencarian operator. Pada ablation cutoff 20%, menghapus hubungan langsung ke asesmen menaikkan AP ketika ringkasan asesmen masih tersedia. Pada threshold tertentu, kenaikan AP juga dapat disertai lebih banyak peringatan keliru. Karena itu, kami membaca AP bersama precision, recall, dan perubahan prediksi per pendaftaran. EduGuard dievaluasi secara retrospektif pada OULAD. Penerapan di UNESA memerlukan data dan evaluasi tersendiri.
