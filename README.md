# EduGuard

EduGuard adalah proyek UAS Graf Sains Data di Universitas Negeri Surabaya. Kami memakai OULAD untuk memperkirakan risiko gagal atau mengundurkan diri pada setiap pendaftaran mata kuliah yang masih aktif.

Model memberi skor pada busur `Enrollment` (R1) dari `Student` ke `ModulePresentation`. Kelas risiko mencakup `Fail` dan `Withdrawn`.

[Proposal UAS](docs/GSD-Proposal.docx) · [Project Overview](PROJECT_OVERVIEW.md)

## Hasil cutoff 20%

B3–O0 meraih AP validasi rata-rata **0,6383** pada perbandingan awal arsitektur dan kedalaman. Setelah O0–O7 dibandingkan pada HeteroConv tiga lapis, **B3–O6** terpilih dengan AP validasi **0,6556**. O6 memakai GATv2Conv pada relasi Enrollment dan arah baliknya di ketiga lapisan. [Rekap validasi](outputs/experiments/cutoff_20_b3_rekap_operator/ringkasan_AP.csv)

| Metrik uji | B3–O6 (rata-rata ± SD) | Logistic Regression |
| --- | ---: | ---: |
| Average Precision (AP) | 0,6596 ± 0,0020 | 0,6205 |
| ROC AUC | 0,7472 ± 0,0008 | 0,7154 |
| Accuracy | 0,7013 ± 0,0028 | 0,6618 |
| Macro F1 | 0,6833 ± 0,0012 | 0,6474 |
| Precision kelas risiko | 0,5959 ± 0,0065 | 0,5412 |
| Recall kelas risiko | 0,6206 ± 0,0128 | 0,6156 |

Hasil B3–O6 diringkas dari tiga seed pada 8.149 pendaftaran uji. Evaluasi model pada cutoff 10% dan 30% masih direncanakan. [Ringkasan uji](outputs/experiments/cutoff_20_evaluasi_uji/ringkasan_uji.csv)

## Notebook

| File | Kode eksperimen | HeteroConv | HGT | Operator | Isi |
| --- | --- | :---: | :---: | :---: | --- |
| [01_EduGuard_EDA_dan_Preprocessing.ipynb](notebooks/01_EduGuard_EDA_dan_Preprocessing.ipynb) | — | — | — | — | EDA dan preprocessing OULAD |
| [02_EduGuard_Konstruksi_Graf.ipynb](notebooks/02_EduGuard_Konstruksi_Graf.ipynb) | — | — | — | — | Konstruksi graf heterogen dan analisis jaringan (ENA) |
| [03_EduGuard_Baseline_Tabular.ipynb](notebooks/03_EduGuard_Baseline_Tabular.ipynb) | — | — | — | — | Baseline Logistic Regression |
| [04_HGT_1L.ipynb](notebooks/04_HGT_1L.ipynb) | A1 | — | ✓ | — | — |
| [05_HGT_2L.ipynb](notebooks/05_HGT_2L.ipynb) | A2 | — | ✓ | — | — |
| [06_HGT_3L.ipynb](notebooks/06_HGT_3L.ipynb) | A3 | — | ✓ | — | — |
| [07_HGT_4L.ipynb](notebooks/07_HGT_4L.ipynb) | A4 | — | ✓ | — | — |
| [08_HeteroConv-O0_1L.ipynb](notebooks/08_HeteroConv-O0_1L.ipynb) | B1 | ✓ | — | O0 | — |
| [09_HeteroConv-O0_2L.ipynb](notebooks/09_HeteroConv-O0_2L.ipynb) | B2 | ✓ | — | O0 | — |
| [10_HeteroConv-O0_3L.ipynb](notebooks/10_HeteroConv-O0_3L.ipynb) | B3 | ✓ | — | O0 | — |
| [11_HeteroConv-O0_4L.ipynb](notebooks/11_HeteroConv-O0_4L.ipynb) | B4 | ✓ | — | O0 | — |
| [12_HeteroConv-O0_1L-HGT_1L.ipynb](notebooks/12_HeteroConv-O0_1L-HGT_1L.ipynb) | C2 | ✓ | ✓ | O0 | — |
| [13_HeteroConv-O0_1L-HGT_2L.ipynb](notebooks/13_HeteroConv-O0_1L-HGT_2L.ipynb) | C3 | ✓ | ✓ | O0 | — |
| [14_HeteroConv-O0_1L-HGT_3L.ipynb](notebooks/14_HeteroConv-O0_1L-HGT_3L.ipynb) | C4 | ✓ | ✓ | O0 | — |
| [15_HeteroConv-O1_3L.ipynb](notebooks/15_HeteroConv-O1_3L.ipynb) | B3–O1 | ✓ | — | O1 | — |
| [16_HeteroConv-O2_3L.ipynb](notebooks/16_HeteroConv-O2_3L.ipynb) | B3–O2 | ✓ | — | O2 | — |
| [17_HeteroConv-O3_3L.ipynb](notebooks/17_HeteroConv-O3_3L.ipynb) | B3–O3 | ✓ | — | O3 | — |
| [18_HeteroConv-O4_3L.ipynb](notebooks/18_HeteroConv-O4_3L.ipynb) | B3–O4 | ✓ | — | O4 | — |
| [19_HeteroConv-O5_3L.ipynb](notebooks/19_HeteroConv-O5_3L.ipynb) | B3–O5 | ✓ | — | O5 | — |
| [20_HeteroConv-O6_3L.ipynb](notebooks/20_HeteroConv-O6_3L.ipynb) | B3–O6 | ✓ | — | O6 | — |
| [21_HeteroConv-O7_3L.ipynb](notebooks/21_HeteroConv-O7_3L.ipynb) | B3–O7 | ✓ | — | O7 | — |
| [22_Rekap_Operator_B3.ipynb](notebooks/22_Rekap_Operator_B3.ipynb) | — | — | — | — | Rekap validasi dan pemilihan konfigurasi B3 |
| [23_Evaluasi_Uji_Cutoff_20.ipynb](notebooks/23_Evaluasi_Uji_Cutoff_20.ipynb) | — | — | — | — | Evaluasi uji cutoff 20% |

## Urutan menjalankan

| Tahap | Nomor notebook |
| --- | --- |
| Data, graf, dan baseline | 01 → 02 → 03 |
| Arsitektur dan kedalaman | 04 → 08 → 12 → 09 → 05 → 10 → 06 → 13 → 11 → 07 → 14 |
| Variasi operator | 15–21 |
| Rekap validasi dan uji | 22 → 23 |

Jika CSV dan checkpoint tersimpan masih lengkap, jalankan 02 → 22 → 23 untuk memperbarui keluaran skema, rekap, dan evaluasi dengan nama node yang sudah diselaraskan.
