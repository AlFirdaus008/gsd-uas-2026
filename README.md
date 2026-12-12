# EduGuard: Deteksi Dini Risiko Kegagalan Akademik Mahasiswa Menggunakan Heterogeneous Graph Neural Network sebagai Prototipe Pendukung Early Warning System UNESA

![Graf satu pendaftaran BBB 2013B dengan edge maju dan edge balik](outputs/ena/contoh_graf_pendaftaran_BBB_2013B.png)

EduGuard adalah proyek Ujian Akhir Semester (UAS) mata kuliah Graf Sains Data, Program Studi S1 Sains Data, Universitas Negeri Surabaya (UNESA). Prototipe ini memperkirakan risiko mahasiswa gagal atau mengundurkan diri dari mata kuliah yang masih diikutinya pada hari prediksi.

Kami menggunakan Open University Learning Analytics Dataset (OULAD). Riwayat akses materi dan pengumpulan tugas hingga hari prediksi digunakan untuk membentuk graf. Model memberi skor risiko pada setiap pendaftaran, yang diwakili oleh edge `Enrollment` (R1) dari `Student` ke `ModulePresentation`. Kelas berisiko mencakup `Fail` dan `Withdrawn`.

Kami membandingkan model graf dengan tiga model tabular yang memakai fitur per pendaftaran: Logistic Regression, XGBoost, dan Multilayer Perceptron (MLP).

[Proposal UAS](docs/GSD-Proposal.docx) | [Project Overview](PROJECT_OVERVIEW.md)

## Rancangan Eksperimen

Pada cutoff 20%, kami membandingkan **3 arsitektur utama** dengan beberapa jumlah lapisan. Angka pada kode menunjukkan jumlah lapisan. Contohnya, B3 berarti HeteroConv tiga lapis.

| Kode    | Arsitektur                            | Jumlah lapisan                           | Konfigurasi |
| ------- | ------------------------------------- | ---------------------------------------- | ----------- |
| A1 - A4 | Heterogeneous Graph Transformer (HGT) | 1 - 4 lapis HGT                          | 4           |
| B1 - B4 | HeteroConv                            | 1 - 4 lapis HeteroConv                   | 4           |
| C2 - C4 | HeteroConv dilanjutkan HGT            | 1 lapis HeteroConv, lalu 1 - 3 lapis HGT | 3           |

Perbandingan awal mencakup **11 konfigurasi**. HeteroConv pada keluarga B dan C memakai O0. Setelah B3 memperoleh AP validasi tertinggi pada tahap awal, kami memakai tiga lapis HeteroConv yang sama untuk menguji **8 konfigurasi operator**, dari O0 sampai O7. Konfigurasi ini menyusun **3 jenis operator**, yaitu `SAGEConv`, `TransformerConv`, dan `GATv2Conv`.

| Kode | Pengaturan operator pada B3                                                                                                                                                             |
| ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| O0   | `TransformerConv` untuk pendaftaran (R1) dan pengumpulan asesmen (R6). Untuk akses materi (R5), `GATv2Conv` pada lapis pertama, lalu `TransformerConv`. Relasi lain memakai `SAGEConv`. |
| O1   | `SAGEConv` untuk semua relasi.                                                                                                                                                          |
| O2   | `TransformerConv` untuk semua relasi.                                                                                                                                                   |
| O3   | O0 dengan `GATv2Conv` pada R6 di semua lapis.                                                                                                                                           |
| O4   | O0 dengan `TransformerConv` pada R5 di semua lapis.                                                                                                                                     |
| O5   | O0 dengan `GATv2Conv` pada R5 di semua lapis.                                                                                                                                           |
| O6   | O0 dengan `GATv2Conv` pada R1 di semua lapis.                                                                                                                                           |
| O7   | O0 dengan `GATv2Conv` pada 10 relasi struktur dan profil di semua lapis.                                                                                                                |

Pengaturan berlaku juga pada edge balik tiap relasi. B3-O0 dipakai di kedua tahap, sehingga totalnya **18 konfigurasi GNN**. Masing-masing dijalankan dengan seed 42, 123, dan 2026, sehingga ada **54 pelatihan GNN**.

## Hasil Cutoff 20%

B3–O0 meraih AP validasi rata-rata **0,6382** pada perbandingan awal arsitektur dan kedalaman. Setelah O0–O7 dibandingkan pada HeteroConv tiga lapis, **B3–O6** terpilih dengan AP validasi **0,6550**. O6 memakai GATv2Conv pada relasi Enrollment dan arah baliknya di ketiga lapisan. [Rekap validasi](outputs/experiments/cutoff_20_b3_rekap_operator/ringkasan_AP.csv)

| Metrik uji             |           B3-O6 | Logistic Regression |         XGBoost |     MLP Tabular |
| ---------------------- | --------------: | ------------------: | --------------: | --------------: |
| Average Precision (AP) | 0,6590 ± 0,0020 |              0,6205 | 0,6046 ± 0,0027 | 0,6226 ± 0,0024 |
| ROC AUC                |          0,7470 |              0,7154 |          0,6960 |          0,7169 |
| Accuracy               |          0,6989 |              0,6618 |          0,6717 |          0,6693 |
| Macro F1               |          0,6822 |              0,6474 |          0,6387 |          0,6518 |
| Precision kelas risiko |          0,5908 |              0,5412 |          0,5697 |          0,5539 |
| Recall kelas risiko    |          0,6290 |              0,6156 |          0,4963 |          0,5982 |

![Grafik batang enam metrik uji untuk empat model pada cutoff 20%](outputs/figures/metrik_uji_cutoff_20.svg)

## Perbandingan Cutoff

| Cutoff | Pendaftaran uji |        AP B3-O6 | Baseline tabular terbaik | AP baseline | Selisih AP (poin persentase) |
| ------ | --------------: | --------------: | ------------------------ | ----------: | ---------------------------: |
| 10%    |           8.403 | 0,5828 ± 0,0025 | Logistic Regression      |      0,5848 |                        -0,19 |
| 20%    |           8.149 | 0,6590 ± 0,0020 | MLP Tabular              |      0,6226 |                        +3,64 |
| 30%    |           7.853 | 0,6902 ± 0,0029 | Logistic Regression      |      0,6515 |                        +3,87 |

![Grafik AP empat model pada cutoff 10%, 20%, dan 30%](outputs/experiments/perbandingan_cutoff/ap_antar_cutoff.png)

Logistic Regression memperoleh AP tertinggi pada cutoff 10%. B3-O6 memperoleh AP tertinggi pada cutoff 20% dan 30%. Setiap cutoff mencakup pendaftaran yang masih aktif pada hari prediksi, sehingga jumlah pendaftaran uji berbeda. [Perbandingan Cutoff](notebooks/26_Perbandingan_Cutoff.ipynb) | [Rekapitulasi Metrik Evaluasi](outputs/experiments/perbandingan_cutoff/ringkasan_metrik.csv)

Ablation cutoff 20% sedang berjalan. Notebook 27 membandingkan B3-O6 lengkap dengan tiga varian yang menghapus R5, R6, atau keduanya beserta edge baliknya. Fitur dan label Enrollment (R1) tetap sama.

## Notebook

| File                                                                                         | Kode eksperimen | HeteroConv | HGT | Operator | Isi                                                    |
| -------------------------------------------------------------------------------------------- | --------------- | :--------: | :-: | :------: | ------------------------------------------------------ |
| [01_EduGuard_EDA_dan_Preprocessing.ipynb](notebooks/01_EduGuard_EDA_dan_Preprocessing.ipynb) | -               |     -      |  -  |    -     | EDA dan preprocessing OULAD                            |
| [02_EduGuard_Konstruksi_Graf.ipynb](notebooks/02_EduGuard_Konstruksi_Graf.ipynb)             | -               |     -      |  -  |    -     | Konstruksi graf heterogen dan analisis jaringan (ENA)  |
| [03_EduGuard_Baseline_Tabular.ipynb](notebooks/03_EduGuard_Baseline_Tabular.ipynb)           | -               |     -      |  -  |    -     | Baseline Logistic Regression, XGBoost, dan MLP         |
| [04_HGT_1L.ipynb](notebooks/04_HGT_1L.ipynb)                                                 | A1              |     -      |  ✓  |    -     | -                                                      |
| [05_HGT_2L.ipynb](notebooks/05_HGT_2L.ipynb)                                                 | A2              |     -      |  ✓  |    -     | -                                                      |
| [06_HGT_3L.ipynb](notebooks/06_HGT_3L.ipynb)                                                 | A3              |     -      |  ✓  |    -     | -                                                      |
| [07_HGT_4L.ipynb](notebooks/07_HGT_4L.ipynb)                                                 | A4              |     -      |  ✓  |    -     | -                                                      |
| [08_HeteroConv-O0_1L.ipynb](notebooks/08_HeteroConv-O0_1L.ipynb)                             | B1              |     ✓      |  -  |    O0    | -                                                      |
| [09_HeteroConv-O0_2L.ipynb](notebooks/09_HeteroConv-O0_2L.ipynb)                             | B2              |     ✓      |  -  |    O0    | -                                                      |
| [10_HeteroConv-O0_3L.ipynb](notebooks/10_HeteroConv-O0_3L.ipynb)                             | B3              |     ✓      |  -  |    O0    | -                                                      |
| [11_HeteroConv-O0_4L.ipynb](notebooks/11_HeteroConv-O0_4L.ipynb)                             | B4              |     ✓      |  -  |    O0    | -                                                      |
| [12_HeteroConv-O0_1L-HGT_1L.ipynb](notebooks/12_HeteroConv-O0_1L-HGT_1L.ipynb)               | C2              |     ✓      |  ✓  |    O0    | -                                                      |
| [13_HeteroConv-O0_1L-HGT_2L.ipynb](notebooks/13_HeteroConv-O0_1L-HGT_2L.ipynb)               | C3              |     ✓      |  ✓  |    O0    | -                                                      |
| [14_HeteroConv-O0_1L-HGT_3L.ipynb](notebooks/14_HeteroConv-O0_1L-HGT_3L.ipynb)               | C4              |     ✓      |  ✓  |    O0    | -                                                      |
| [15_HeteroConv-O1_3L.ipynb](notebooks/15_HeteroConv-O1_3L.ipynb)                             | B3–O1           |     ✓      |  -  |    O1    | -                                                      |
| [16_HeteroConv-O2_3L.ipynb](notebooks/16_HeteroConv-O2_3L.ipynb)                             | B3–O2           |     ✓      |  -  |    O2    | -                                                      |
| [17_HeteroConv-O3_3L.ipynb](notebooks/17_HeteroConv-O3_3L.ipynb)                             | B3–O3           |     ✓      |  -  |    O3    | -                                                      |
| [18_HeteroConv-O4_3L.ipynb](notebooks/18_HeteroConv-O4_3L.ipynb)                             | B3–O4           |     ✓      |  -  |    O4    | -                                                      |
| [19_HeteroConv-O5_3L.ipynb](notebooks/19_HeteroConv-O5_3L.ipynb)                             | B3–O5           |     ✓      |  -  |    O5    | -                                                      |
| [20_HeteroConv-O6_3L.ipynb](notebooks/20_HeteroConv-O6_3L.ipynb)                             | B3–O6           |     ✓      |  -  |    O6    | -                                                      |
| [21_HeteroConv-O7_3L.ipynb](notebooks/21_HeteroConv-O7_3L.ipynb)                             | B3–O7           |     ✓      |  -  |    O7    | -                                                      |
| [22_Operator_HeteroConv.ipynb](notebooks/22_Operator_HeteroConv.ipynb)                       | -               |     -      |  -  |    -     | Rekap validasi dan pemilihan konfigurasi B3            |
| [23_Evaluasi_Cutoff20.ipynb](notebooks/23_Evaluasi_Cutoff20.ipynb)                           | -               |     -      |  -  |    -     | Evaluasi uji cutoff 20%                                |
| [24_Evaluasi_Cutoff10.ipynb](notebooks/24_Evaluasi_Cutoff10.ipynb)                           | B3-O6           |     ✓      |  -  |    O6    | Evaluasi GNN dan tiga baseline tabular pada cutoff 10% |
| [25_Evaluasi_Cutoff30.ipynb](notebooks/25_Evaluasi_Cutoff30.ipynb)                           | B3-O6           |     ✓      |  -  |    O6    | Evaluasi GNN dan tiga baseline tabular pada cutoff 30% |
| [26_Perbandingan_Cutoff.ipynb](notebooks/26_Perbandingan_Cutoff.ipynb)                       | -               |     -      |  -  |    -     | Perbandingan metrik uji pada cutoff 10%, 20%, dan 30%  |
| `27_Ablation_Study.ipynb`                                                                    | B3-O6           |     ✓      |  -  |    O6    | Ablation R5 dan R6 pada cutoff 20%, sedang berjalan    |

## Urutan menjalankan

| Tahap                     | Nomor notebook                                       |
| ------------------------- | ---------------------------------------------------- |
| Data, graf, dan baseline  | 01 → 02 → 03                                         |
| Arsitektur dan kedalaman  | 04 → 08 → 12 → 09 → 05 → 10 → 06 → 13 → 11 → 07 → 14 |
| Variasi operator          | 15–21                                                |
| Rekap validasi dan uji    | 22 → 23                                              |
| Evaluasi cutoff 10%       | 24                                                   |
| Evaluasi cutoff 30%       | 25                                                   |
| Perbandingan antar-cutoff | 26                                                   |
| Ablation study            | 27                                                   |
