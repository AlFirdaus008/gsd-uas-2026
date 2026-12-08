# EduGuard

EduGuard adalah proyek UAS Graf Sains Data di Universitas Negeri Surabaya. Kami memakai OULAD untuk memperkirakan risiko gagal atau mengundurkan diri pada setiap pendaftaran mata kuliah yang masih aktif.

Di graf, satu pendaftaran adalah busur `Enrollment` yang menghubungkan mahasiswa dengan mata kuliah pada satu periode. Model memberi skor pada busur tersebut. Kelas berisiko mencakup `Fail` dan `Withdrawn`. Kelas lainnya mencakup `Pass` dan `Distinction`.

## Notebook

| File                                                                                         | Kode Eksperimen | HeteroConv | HGT | O0  | O1 |
| -------------------------------------------------------------------------------------------- | --------------- | ---------- | --- | --- | --- |
| [01_EduGuard_EDA_dan_Preprocessing.ipynb](notebooks/01_EduGuard_EDA_dan_Preprocessing.ipynb) | -               | -          | -   | -   | - |
| [02_EduGuard_Konstruksi_Graf.ipynb](notebooks/02_EduGuard_Konstruksi_Graf.ipynb)             | -               | -          | -   | -   | - |
| [03_EduGuard_Baseline_Tabular.ipynb](notebooks/03_EduGuard_Baseline_Tabular.ipynb)           | -               | -          | -   | -   | - |
| [04_HGT_1L.ipynb](notebooks/04_HGT_1L.ipynb)                                                 | A1              | -          | ✓   | -   | - |
| [05_HGT_2L.ipynb](notebooks/05_HGT_2L.ipynb)                                                 | A2              | -          | ✓   | -   | - |
| [06_HGT_3L.ipynb](notebooks/06_HGT_3L.ipynb)                                                 | A3              | -          | ✓   | -   | - |
| [07_HGT_4L.ipynb](notebooks/07_HGT_4L.ipynb)                                                 | A4              | -          | ✓   | -   | - |
| [08_HeteroConv-O0_1L.ipynb](notebooks/08_HeteroConv-O0_1L.ipynb)                             | B1              | ✓          | -   | ✓   | - |
| [09_HeteroConv-O0_2L.ipynb](notebooks/09_HeteroConv-O0_2L.ipynb)                             | B2              | ✓          | -   | ✓   | - |
| [10_HeteroConv-O0_3L.ipynb](notebooks/10_HeteroConv-O0_3L.ipynb)                             | B3              | ✓          | -   | ✓   | - |
| [11_HeteroConv-O0_4L.ipynb](notebooks/11_HeteroConv-O0_4L.ipynb)                             | B4              | ✓          | -   | ✓   | - |
| [12_HeteroConv-O0_1L-HGT_1L.ipynb](notebooks/12_HeteroConv-O0_1L-HGT_1L.ipynb)               | C2              | ✓          | ✓   | ✓   | - |
| [13_HeteroConv-O0_1L-HGT_2L.ipynb](notebooks/13_HeteroConv-O0_1L-HGT_2L.ipynb)               | C3              | ✓          | ✓   | ✓   | - |
| [14_HeteroConv-O0_1L-HGT_3L.ipynb](notebooks/14_HeteroConv-O0_1L-HGT_3L.ipynb)               | C4              | ✓          | ✓   | ✓   | - |
| [15_HeteroConv-O1_3L.ipynb](notebooks/15_HeteroConv-O1_3L.ipynb) | B3–O1 | ✓ | - | - | ✓ |

[Proposal UAS](docs/GSD-Proposal.docx) · [Project Overview](PROJECT_OVERVIEW.md)

## Urutan Menjalankan

1. Jalankan notebook 01, 02, dan 03 untuk menyiapkan data, membangun graf, dan melihat hasil baseline.
2. Jalankan eksperimen sesuai urutan berikut agar hasil pembanding sudah tersedia.

| Urutan | Kode Eksperimen    | Nomor File         |
| ------ | ------------------ | ------------------ |
| 1      | A1, B1, C2, B2, A2 | 04, 08, 12, 09, 05 |
| 2      | B3, A3, C3         | 10, 06, 13         |
| 3      | B4, A4, C4         | 11, 07, 14         |

