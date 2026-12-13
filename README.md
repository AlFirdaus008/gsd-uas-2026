# EduGuard: Deteksi Dini Risiko Kegagalan Akademik Mahasiswa Menggunakan Heterogeneous Graph Neural Network sebagai Prototipe Pendukung Early Warning System UNESA

![Graf satu pendaftaran BBB 2013B dengan edge maju dan edge balik](outputs/ena/contoh_graf_pendaftaran_BBB_2013B.png)

EduGuard adalah proyek Ujian Akhir Semester (UAS) mata kuliah Graf Sains Data, Program Studi S1 Sains Data, Universitas Negeri Surabaya (UNESA). Prototipe ini memperkirakan risiko mahasiswa gagal atau mengundurkan diri dari mata kuliah yang masih diikutinya pada hari prediksi.

Kami menggunakan Open University Learning Analytics Dataset (OULAD). Riwayat akses materi dan pengumpulan tugas hingga hari prediksi digunakan untuk membentuk graf. Model memberi skor risiko pada setiap pendaftaran, yang diwakili oleh edge `Enrollment` (R1) dari `Student` ke `ModulePresentation`. Kelas berisiko mencakup `Fail` dan `Withdrawn`.

Nama node dan relasi mengikuti skema bahasa Inggris EduGuard. Pada graf, Enrollment adalah edge `Student → ModulePresentation` dengan nama relasi `enrolls_in` (R1). Pengumpulan asesmen memakai edge `Student → Assessment` dengan nama relasi `submits` (R6). Kode graf memakai ID `R1`–`R13` dan `rev_R1`–`rev_R13` untuk arah balik. [Skema lengkap](PROJECT_OVERVIEW.md)

Dalam proyek ini, **cutoff** berarti batas waktu pengamatan sekaligus hari ketika model membuat prediksi. Kami menetapkan batas ini karena prediksi risiko dibuat saat perkuliahan masih berjalan. Untuk fitur aktivitas, kami memakai catatan dari hari ke-0 sampai hari cutoff, termasuk aktivitas pada hari cutoff itu sendiri. Model memberi skor risiko pada pendaftaran yang masih aktif saat itu.

Kami menghitung hari cutoff dengan mengalikan persentase yang dipilih (10%, 20%, atau 30%) dengan durasi penyelenggaraan mata kuliah dari kolom `module_presentation_length` di tabel `courses`, lalu membulatkan hasilnya ke bawah. Misalnya, cutoff 20% pada mata kuliah berdurasi 240 hari jatuh pada hari ke-48. Aktivitas hingga hari ke-48 masuk sebagai fitur, dan aktivitas mulai hari ke-49 berada di luar batas pengamatan.

Kami membandingkan model graf dengan tiga model tabular yang membaca satu baris fitur per pendaftaran. Ketiganya adalah Logistic Regression, XGBoost, dan Multilayer Perceptron (MLP).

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

Mahasiswa yang mengambil dua mata kuliah dapat memiliki dua hasil berbeda. Karena itu, label risiko melekat pada hubungan pendaftaran, yaitu edge Enrollment (R1). Model graf juga membaca hubungan ke materi, asesmen, dan data profil mahasiswa. Kami menguji nilai tambah hubungan itu dengan tiga pembanding yang memakai fitur per pendaftaran: model linear (Logistic Regression), gabungan pohon keputusan (XGBoost), dan jaringan saraf tabular (MLP). [Kuzilek dkk., 2017, Scientific Data](https://doi.org/10.1038/sdata.2017.171) dan [Wang dkk., 2023, IEEE Transactions on Big Data](https://doi.org/10.1109/TBDATA.2022.3177455)

### Arsitektur dan Kedalaman

| Arsitektur                            | Cara kerja                                                                                                                                                                       | Alasan dipakai di EduGuard                                                                                                                                                                                                                       | Referensi                                                                                                                                                                                                                        |
| ------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Heterogeneous Graph Transformer (HGT) | Menghitung bobot pesan dengan parameter yang bergantung pada tipe node sumber, tipe relasi, dan tipe node tujuan.                                                                | Relasi pendaftaran, akses materi, dan pengumpulan asesmen memiliki makna berbeda. HGT memberi cara untuk mempertimbangkan perbedaan itu saat membangun representasi Student dan ModulePresentation, dua node pada edge yang kami klasifikasikan. | [Hu dkk., 2020, The Web Conference](https://doi.org/10.1145/3366423.3380027)                                                                                                                                                     |
| HeteroConv                            | Menjalankan operator terpisah untuk setiap tipe relasi, lalu menggabungkan keluaran operator yang menuju tipe node yang sama. EduGuard memakai rata-rata untuk penggabungan ini. | Fleksibilitas ini memungkinkan kami membandingkan SAGEConv, TransformerConv, dan GATv2Conv pada relasi tertentu, misalnya Enrollment, sambil mempertahankan operator relasi lain pada pengujian satu relasi.                                     | [Wang dkk., 2023, IEEE Transactions on Big Data](https://doi.org/10.1109/TBDATA.2022.3177455) dan [dokumentasi HeteroConv](https://pytorch-geometric.readthedocs.io/en/stable/generated/torch_geometric.nn.conv.HeteroConv.html) |
| HeteroConv lalu HGT                   | Lapis HeteroConv mengolah relasi dengan operator yang ditetapkan. Keluaran lapis pertama masuk ke satu hingga tiga lapis HGT untuk pertukaran pesan berikutnya.                  | Kami merancang kombinasi ini untuk menguji apakah attention HGT pada lapis lanjutan bermanfaat setelah pesan awal diproses sesuai tipe relasinya. Perbandingan dilakukan dengan HGT dan HeteroConv pada jumlah lapisan yang sama.                | [Hu dkk., 2020, dasar HGT](https://doi.org/10.1145/3366423.3380027) dan [You dkk., 2020, eksplorasi susunan lapisan](https://proceedings.neurips.cc/paper_files/paper/2020/hash/c5c3d4fe6b2cc463c7d7ecba17cc9de7-Abstract.html)  |

Kami membandingkan beberapa kedalaman karena setiap lapis tambahan memungkinkan informasi dari node yang lebih jauh ikut membentuk representasi. Pada arsitektur gabungan, referensi mendukung mekanisme HGT dan cara mengeksplorasi desain GNN. Susunan HeteroConv lalu HGT adalah pilihan yang diuji dalam proyek ini.

#### Pertimbangan R-GCN dan HAN

- **R-GCN** memakai transformasi yang berbeda untuk tiap relasi dalam satu skema konvolusi. Ini relevan untuk graf EduGuard yang memiliki banyak tipe relasi. Kami memilih HeteroConv untuk pertanyaan eksperimen yang lebih spesifik, yaitu bagaimana hasil berubah ketika operator seperti SAGEConv atau GATv2Conv dipertukarkan pada relasi yang sama. R-GCN bisa menjadi pembanding tambahan untuk menguji konvolusi relasional. [Schlichtkrull dkk., 2018, ESWC](https://doi.org/10.1007/978-3-319-93417-4_38)
- **HAN** memberi bobot pada tetangga dan pada pola lintasan bertipe (_meta-path_). Untuk EduGuard, contohnya adalah Student → LearningResource → Student, yang menghubungkan mahasiswa lewat materi yang sama. Memasukkan HAN akan menambah keputusan tentang lintasan mana yang dibentuk dan dibandingkan. Kami membatasi eksperimen pada relasi langsung yang sudah ada agar variasi yang diuji tetap berfokus pada susunan lapis dan operatornya. [Wang dkk., 2019, The Web Conference](https://doi.org/10.1145/3308558.3313562)

### Operator per Relasi

SAGEConv merangkum fitur tetangga dengan rata-rata. TransformerConv membobot pesan lewat attention berbasis query dan key. GATv2Conv memungkinkan urutan bobot tetangga berubah mengikuti node penerima. Ketiga mekanisme ini memberi pilihan antara rata-rata sederhana dan pembobotan yang dipelajari dari data. [Hamilton dkk., 2017](https://proceedings.neurips.cc/paper/2017/hash/5dd9db5e-Abstract.html), [Shi dkk., 2021](https://doi.org/10.24963/IJCAI.2021/214) dan [Brody dkk., 2022](https://openreview.net/forum?id=F72ximsx7C1)

| Relasi dan edge balik                  | Alasan pemilihan operator                                                                                                                                                                                      |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Pendaftaran (R1)                       | TransformerConv menjadi acuan untuk membobot pesan antara mahasiswa dan penyelenggaraan. GATv2Conv menjadi alternatif karena satu penyelenggaraan menerima pesan dari banyak mahasiswa dengan riwayat berbeda. |
| Akses materi (R5)                      | GATv2Conv pada lapis pertama menguji apakah bobot masing-masing materi bisa disesuaikan dengan node penerima. TransformerConv pada lapis berikutnya membobot pesan dari fitur node yang sudah diperbarui.      |
| Pengumpulan asesmen (R6)               | TransformerConv memungkinkan pesan dari asesmen yang berbeda mendapat bobot berbeda. GATv2Conv menjadi pembanding untuk menguji cara pembobotan lain pada relasi yang sama.                                    |
| Struktur dan profil (R2–R4 dan R7–R13) | SAGEConv merangkum konteks modul, periode, katalog, tipe aktivitas, dan profil dengan rata-rata. GATv2Conv diuji pada kelompok ini untuk melihat apakah pembobotan per tetangga membantu.                      |

Kami juga menguji SAGEConv seragam dan TransformerConv seragam sebagai pembanding untuk melihat apakah pengaturan operator per relasi memberi nilai tambah.

## Rancangan Eksperimen

Pada cutoff 20%, kami membandingkan **3 arsitektur utama** dengan beberapa jumlah lapisan. Angka pada kode menunjukkan jumlah lapisan. Contohnya, B3 berarti HeteroConv tiga lapis.

| Kode    | Arsitektur                            | Jumlah lapisan                           | Konfigurasi |
| ------- | ------------------------------------- | ---------------------------------------- | ----------- |
| A1 - A4 | Heterogeneous Graph Transformer (HGT) | 1 - 4 lapis HGT                          | 4           |
| B1 - B4 | HeteroConv                            | 1 - 4 lapis HeteroConv                   | 4           |
| C2 - C4 | HeteroConv dilanjutkan HGT            | 1 lapis HeteroConv, lalu 1 - 3 lapis HGT | 3           |

Perbandingan awal mencakup **11 konfigurasi**. HeteroConv pada keluarga B dan C memakai O0 (TransformerConv pada R1 dan R6, GATv2Conv dan TransformerConv pada R5, SAGEConv pada relasi lain). Setelah B3 (HeteroConv 3 Layer) memperoleh AP validasi tertinggi pada tahap awal, kami memakai tiga lapis HeteroConv yang sama untuk menguji **8 konfigurasi operator**, dari O0 sampai O7. Konfigurasi ini menyusun **3 jenis operator**, yaitu `SAGEConv`, `TransformerConv`, dan `GATv2Conv`.

| Kode | Pengaturan operator pada B3 (HeteroConv 3 Layer)                                                                                                                                        |
| ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| O0   | `TransformerConv` untuk pendaftaran (R1) dan pengumpulan asesmen (R6). Untuk akses materi (R5), `GATv2Conv` pada lapis pertama, lalu `TransformerConv`. Relasi lain memakai `SAGEConv`. |
| O1   | `SAGEConv` untuk semua relasi.                                                                                                                                                          |
| O2   | `TransformerConv` untuk semua relasi.                                                                                                                                                   |
| O3   | O0 dengan `GATv2Conv` pada R6 di semua lapis.                                                                                                                                           |
| O4   | O0 dengan `TransformerConv` pada R5 di semua lapis.                                                                                                                                     |
| O5   | O0 dengan `GATv2Conv` pada R5 di semua lapis.                                                                                                                                           |
| O6   | O0 dengan `GATv2Conv` pada R1 di semua lapis.                                                                                                                                           |
| O7   | O0 dengan `GATv2Conv` pada 10 relasi struktur dan profil di semua lapis.                                                                                                                |

Pengaturan berlaku juga pada edge balik tiap relasi. B3-O0 (HeteroConv 3 Layer, dengan TransformerConv pada R1 dan R6, GATv2Conv dan TransformerConv pada R5, SAGEConv pada relasi lain) dipakai di kedua tahap, sehingga totalnya **18 konfigurasi GNN**. Masing-masing dijalankan dengan seed 42, 123, dan 2026, sehingga ada **54 pelatihan GNN**.

## Alur Pelatihan dan Evaluasi

```mermaid
flowchart TD
    A["Load OULAD Data"] --> B["OULAD EDA"]
    B --> C["Preprocessing"]
    C --> C1["Join Tables, Handle Missing Values, Summarize Activity"]
    C1 --> D["Cutoff Features and Labels"]
    D --> D1["Period-Based Split, No Student Overlap"]
    D1 --> E["Heterogeneous Graph Construction"]
    E --> F["Network Analysis (ENA)"]
    F --> G["GNN Architecture and Depth at 20%"]
    G --> H["Per-Relation Operator Tests at 20%"]
    D1 --> I["Tabular Training at 20%"]
    H --> J["20% Training and Validation Summary"]
    I --> J
    J --> K["10% Evaluation"]
    J --> L["20% Evaluation"]
    J --> M["30% Evaluation"]
    K --> N["Cross-Cutoff Results"]
    L --> N
    M --> N
    N --> O["R5/R6 Ablation at 20%"]
    O --> P["Risk Detection Analysis"]

    classDef default fill:#fff,stroke:#000,stroke-width:2px,color:#000;
    classDef detail fill:#fff,stroke:#000,stroke-width:1.5px,color:#000,font-size:12px;
    class C1,D1 detail;
    linkStyle default stroke:#000,stroke-width:2px;
```

1. **Siapkan data untuk tiap cutoff.** Gunakan fitur yang tersedia sampai 10%, 20%, atau 30% durasi perkuliahan. Bentuk data latih, validasi, dan uji. Pelajari transformasi fitur dari data latih.
2. **Latih dan pilih konfigurasi GNN pada cutoff 20%.** Bandingkan arsitektur dan kedalaman lebih dahulu, lalu bandingkan operator pada HeteroConv tiga lapis. Gunakan seed 42, 123, dan 2026. Untuk tiap seed, simpan checkpoint dengan AP validasi tertinggi. Rata-rata AP validasi menentukan konfigurasi terpilih.
3. **Latih ulang model pada cutoff 10% dan 30%.** Gunakan konfigurasi GNN yang sama. Latih juga Logistic Regression, XGBoost, dan MLP pada tiap cutoff. Pilih checkpoint GNN dan threshold klasifikasi dari validasi pada cutoff yang sama. Threshold dipilih berdasarkan Macro F1.
4. **Evaluasi pada data uji.** Bandingkan GNN dan baseline pada pendaftaran yang sama di setiap cutoff. Laporkan Average Precision (AP), ROC AUC, accuracy, Macro F1, precision, dan recall kelas risiko. AP dipakai untuk membandingkan urutan skor risiko, sedangkan precision dan recall menunjukkan kinerja pada threshold yang dipilih. [Saito dan Rehmsmeier, 2015](https://doi.org/10.1371/journal.pone.0118432)
5. **Uji kontribusi relasi pada cutoff 20%.** Latih ulang model lengkap dan varian yang menghapus R5, R6, atau keduanya. Bandingkan metrik uji, lalu periksa perubahan deteksi kasus risiko untuk model lengkap dan varian tanpa R6.

## Hasil Cutoff 20%

B3-O0 (HeteroConv 3 Layer, dengan TransformerConv pada R1 dan R6, GATv2Conv dan TransformerConv pada R5, SAGEConv pada relasi lain) memperoleh AP validasi rata-rata **0,6382** pada perbandingan arsitektur dan kedalaman. Pada tahap berikutnya, B3-O6 (HeteroConv 3 Layer, dengan GATv2Conv pada Enrollment dan edge baliknya) memperoleh AP validasi tertinggi, **0,6550**. Varian dengan SAGEConv seragam memperoleh 0,6474 dan varian dengan TransformerConv seragam memperoleh 0,6428. [Rekap arsitektur](outputs/experiments/cutoff_20_b3_rekap_operator/metrik_validasi_lengkap.csv) dan [Rekap operator per seed](outputs/experiments/cutoff_20_b3_rekap_operator/ringkasan_AP.csv)

| Metrik uji             | B3-O6 (HeteroConv 3 Layer, dengan GATv2Conv pada Enrollment dan edge baliknya) | Logistic Regression |         XGBoost |     MLP Tabular |
| ---------------------- | -----------------------------------------------------------------------------: | ------------------: | --------------: | --------------: |
| Average Precision (AP) |                                                                0,6590 ± 0,0020 |              0,6205 | 0,6046 ± 0,0027 | 0,6226 ± 0,0024 |
| ROC AUC                |                                                                         0,7470 |              0,7154 |          0,6960 |          0,7169 |
| Accuracy               |                                                                         0,6989 |              0,6618 |          0,6717 |          0,6693 |
| Macro F1               |                                                                         0,6822 |              0,6474 |          0,6387 |          0,6518 |
| Precision kelas risiko |                                                                         0,5908 |              0,5412 |          0,5697 |          0,5539 |
| Recall kelas risiko    |                                                                         0,6290 |              0,6156 |          0,4963 |          0,5982 |

## Perbandingan Cutoff

| Cutoff | Pendaftaran uji | AP B3-O6 (HeteroConv 3 Layer, dengan GATv2Conv pada Enrollment dan edge baliknya) | Baseline tabular terbaik | AP baseline | Selisih AP (poin persentase) |
| ------ | --------------: | --------------------------------------------------------------------------------: | ------------------------ | ----------: | ---------------------------: |
| 10%    |           8.403 |                                                                   0,5828 ± 0,0025 | Logistic Regression      |      0,5848 |                        -0,19 |
| 20%    |           8.149 |                                                                   0,6590 ± 0,0020 | MLP Tabular              |      0,6226 |                        +3,64 |
| 30%    |           7.853 |                                                                   0,6902 ± 0,0029 | Logistic Regression      |      0,6515 |                        +3,87 |

Logistic Regression memperoleh AP tertinggi pada cutoff 10%. B3-O6 (HeteroConv 3 Layer, dengan GATv2Conv pada Enrollment dan edge baliknya) memperoleh AP tertinggi pada cutoff 20% dan 30%. Setiap cutoff mencakup pendaftaran yang masih aktif pada hari prediksi, sehingga jumlah pendaftaran uji berbeda. [Perbandingan Cutoff](notebooks/26_Perbandingan_Cutoff.ipynb) | [Rekapitulasi Metrik Evaluasi](outputs/experiments/perbandingan_cutoff/ringkasan_metrik.csv)

## Ablation pada Cutoff 20%

B3-O6 lengkap (HeteroConv 3 Layer, dengan GATv2Conv pada Enrollment dan edge baliknya) dan tiga varian penghapusan edge diuji pada cutoff 20%. Penghapusan mencakup arah balik, dengan fitur dan label Enrollment (R1) tetap tersedia.

| Varian                                                                                 | AP uji (rata-rata ± SD) | Selisih AP (poin persentase) |
| -------------------------------------------------------------------------------------- | ----------------------: | ---------------------------: |
| B3-O6 lengkap (HeteroConv 3 Layer, dengan GATv2Conv pada Enrollment dan edge baliknya) |         0,6593 ± 0,0016 |                         0,00 |
| Tanpa R5                                                                               |         0,6493 ± 0,0137 |                        −0,99 |
| Tanpa R6                                                                               |         0,6685 ± 0,0039 |                        +0,93 |
| Tanpa R5 dan R6                                                                        |         0,6560 ± 0,0199 |                        −0,33 |

AP tanpa R6 naik pada ketiga seed. Pada seed 123, jumlah kasus risiko yang terdeteksi bertambah 160 dan peringatan keliru bertambah 268. Pada seed 42 dan 2026, jumlah kasus risiko yang terdeteksi masing-masing turun 75 dan 23. Ringkasan pengumpulan asesmen tetap tersedia pada R1. Ablation ini mencerminkan cutoff 20%. [Proses Ablation Study](notebooks/27_Ablation_Study.ipynb), [Perbandingan Ablation](notebooks/28_Perbandingan_Deteksi_Risiko.ipynb) dan [Ablation Study](outputs/experiments/cutoff_20_ablation/ringkasan_uji.csv)

## Notebooks

| File                                                                                         | Kode eksperimen | HeteroConv | HGT | Operator | Isi                                                                   |
| -------------------------------------------------------------------------------------------- | --------------- | :--------: | :-: | :------: | --------------------------------------------------------------------- |
| [01_EduGuard_EDA_dan_Preprocessing.ipynb](notebooks/01_EduGuard_EDA_dan_Preprocessing.ipynb) | -               |     -      |  -  |    -     | EDA dan preprocessing OULAD                                           |
| [02_EduGuard_Konstruksi_Graf.ipynb](notebooks/02_EduGuard_Konstruksi_Graf.ipynb)             | -               |     -      |  -  |    -     | Konstruksi graf heterogen dan analisis jaringan (ENA)                 |
| [03_EduGuard_Baseline_Tabular.ipynb](notebooks/03_EduGuard_Baseline_Tabular.ipynb)           | -               |     -      |  -  |    -     | Baseline Logistic Regression, XGBoost, dan MLP                        |
| [04_HGT_1L.ipynb](notebooks/04_HGT_1L.ipynb)                                                 | A1              |     -      |  ✓  |    -     | -                                                                     |
| [05_HGT_2L.ipynb](notebooks/05_HGT_2L.ipynb)                                                 | A2              |     -      |  ✓  |    -     | -                                                                     |
| [06_HGT_3L.ipynb](notebooks/06_HGT_3L.ipynb)                                                 | A3              |     -      |  ✓  |    -     | -                                                                     |
| [07_HGT_4L.ipynb](notebooks/07_HGT_4L.ipynb)                                                 | A4              |     -      |  ✓  |    -     | -                                                                     |
| [08_HeteroConv-O0_1L.ipynb](notebooks/08_HeteroConv-O0_1L.ipynb)                             | B1              |     ✓      |  -  |    O0    | -                                                                     |
| [09_HeteroConv-O0_2L.ipynb](notebooks/09_HeteroConv-O0_2L.ipynb)                             | B2              |     ✓      |  -  |    O0    | -                                                                     |
| [10_HeteroConv-O0_3L.ipynb](notebooks/10_HeteroConv-O0_3L.ipynb)                             | B3              |     ✓      |  -  |    O0    | -                                                                     |
| [11_HeteroConv-O0_4L.ipynb](notebooks/11_HeteroConv-O0_4L.ipynb)                             | B4              |     ✓      |  -  |    O0    | -                                                                     |
| [12_HeteroConv-O0_1L-HGT_1L.ipynb](notebooks/12_HeteroConv-O0_1L-HGT_1L.ipynb)               | C2              |     ✓      |  ✓  |    O0    | -                                                                     |
| [13_HeteroConv-O0_1L-HGT_2L.ipynb](notebooks/13_HeteroConv-O0_1L-HGT_2L.ipynb)               | C3              |     ✓      |  ✓  |    O0    | -                                                                     |
| [14_HeteroConv-O0_1L-HGT_3L.ipynb](notebooks/14_HeteroConv-O0_1L-HGT_3L.ipynb)               | C4              |     ✓      |  ✓  |    O0    | -                                                                     |
| [15_HeteroConv-O1_3L.ipynb](notebooks/15_HeteroConv-O1_3L.ipynb)                             | B3              |     ✓      |  -  |    O1    | -                                                                     |
| [16_HeteroConv-O2_3L.ipynb](notebooks/16_HeteroConv-O2_3L.ipynb)                             | B3              |     ✓      |  -  |    O2    | -                                                                     |
| [17_HeteroConv-O3_3L.ipynb](notebooks/17_HeteroConv-O3_3L.ipynb)                             | B3              |     ✓      |  -  |    O3    | -                                                                     |
| [18_HeteroConv-O4_3L.ipynb](notebooks/18_HeteroConv-O4_3L.ipynb)                             | B3              |     ✓      |  -  |    O4    | -                                                                     |
| [19_HeteroConv-O5_3L.ipynb](notebooks/19_HeteroConv-O5_3L.ipynb)                             | B3              |     ✓      |  -  |    O5    | -                                                                     |
| [20_HeteroConv-O6_3L.ipynb](notebooks/20_HeteroConv-O6_3L.ipynb)                             | B3              |     ✓      |  -  |    O6    | -                                                                     |
| [21_HeteroConv-O7_3L.ipynb](notebooks/21_HeteroConv-O7_3L.ipynb)                             | B3              |     ✓      |  -  |    O7    | -                                                                     |
| [22_Evaluasi_Operator_HeteroConv.ipynb](notebooks/22_Evaluasi_Operator_HeteroConv.ipynb)     | -               |     -      |  -  |    -     | Rekap validasi dan pemilihan konfigurasi B3 (HeteroConv 3 Layer)      |
| [23_Evaluasi_Cutoff20.ipynb](notebooks/23_Evaluasi_Cutoff20.ipynb)                           | -               |     -      |  -  |    -     | Evaluasi uji cutoff 20%                                               |
| [24_Evaluasi_Cutoff10.ipynb](notebooks/24_Evaluasi_Cutoff10.ipynb)                           | B3-O6           |     ✓      |  -  |    O6    | Evaluasi GNN dan tiga baseline tabular pada cutoff 10%                |
| [25_Evaluasi_Cutoff30.ipynb](notebooks/25_Evaluasi_Cutoff30.ipynb)                           | B3-O6           |     ✓      |  -  |    O6    | Evaluasi GNN dan tiga baseline tabular pada cutoff 30%                |
| [26_Perbandingan_Cutoff.ipynb](notebooks/26_Perbandingan_Cutoff.ipynb)                       | -               |     -      |  -  |    -     | Perbandingan metrik uji pada cutoff 10%, 20%, dan 30%                 |
| [27_Ablation_Study.ipynb](notebooks/27_Ablation_Study.ipynb)                                 | B3-O6           |     ✓      |  -  |    O6    | Ablation R5 dan R6 pada cutoff 20%                                    |
| [28_Perbandingan_Deteksi_Risiko.ipynb](notebooks/28_Perbandingan_Deteksi_Risiko.ipynb)       | B3-O6           |     ✓      |  -  |    O6    | Perbandingan graf lengkap dan varian tanpa relasi pengumpulan asesmen |

## Urutan Running Notebooks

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

## Kesimpulan Eksperimen Penelitian

**Model terbaik berdasarkan AP uji.** Logistic Regression unggul pada cutoff 10% (0,5848). B3-O6 (HeteroConv 3 Layer, dengan GATv2Conv pada Enrollment dan edge baliknya) unggul pada cutoff 20% (0,6590) dan 30% (0,6902).

![AP uji pada tiga cutoff. Logistic Regression unggul pada 10%, dan B3-O6 unggul pada 20% dan 30%.](outputs/experiments/perbandingan_cutoff/ap_antar_cutoff.png)

**Hasil ablation pada cutoff 20%.** Varian tanpa R6 mencapai AP 0,6685, naik 0,93 poin persentase dibandingkan graf lengkap yang dilatih ulang pada eksperimen yang sama. [Grafik ablation](outputs/experiments/cutoff_20_ablation/metrik_uji_ablation.png)

| Nomor | Pertanyaan penelitian                                                                                                                                                                        | Jawaban                                                                                                                                                                                                                       |
| ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Utama | Seberapa baik GNN heterogen mendeteksi risiko gagal atau mengundurkan diri dari mata kuliah dibandingkan model tabular ketika keduanya menggunakan data yang tersedia pada awal perkuliahan? | Pada OULAD, B3-O6 (HeteroConv 3 Layer, dengan GATv2Conv pada Enrollment dan edge baliknya) unggul atas ketiga model tabular pada cutoff 20% dan 30%. Pada cutoff 10%, Logistic Regression memperoleh AP tertinggi.            |
| RQ1   | Seberapa baik GNN mendeteksi kelas risiko dibandingkan model tabular?                                                                                                                        | Selisih AP B3-O6 (HeteroConv 3 Layer, dengan GATv2Conv pada Enrollment dan edge baliknya) terhadap baseline tabular terbaik adalah −0,19 poin persentase pada cutoff 10%, +3,64 pada 20%, dan +3,87 pada 30%.                 |
| RQ2   | Bagaimana pilihan operator per relasi memengaruhi prediksi?                                                                                                                                  | Pada cutoff 20%, B3-O6 (HeteroConv 3 Layer, dengan GATv2Conv pada Enrollment dan edge baliknya) mencapai AP validasi 0,6550, dibandingkan 0,6382 pada susunan operator acuan.                                                 |
| RQ3   | Bagaimana jumlah dan susunan lapisan memengaruhi prediksi?                                                                                                                                   | Pada perbandingan awal di cutoff 20%, HeteroConv tiga lapis memperoleh AP validasi tertinggi (0,6382), di atas konfigurasi terbaik HGT (0,6233) dan gabungan HeteroConv–HGT (0,6329).                                         |
| RQ4   | Apakah tugas tambahan memprediksi skor asesmen memperbaiki klasifikasi risiko?                                                                                                               | Pertanyaan ini belum diuji. Eksperimen berfokus pada klasifikasi risiko pendaftaran. Ablation R6 menguji penghapusan hubungan ke asesmen, sedangkan pertanyaan ini memerlukan percobaan yang menambahkan tugas prediksi skor. |

Hasil dari penelitian ini mengungkapkan bahwa pilihan arsitektur, operator, dan keberadaan relasi perlu diuji secara terpisah. O6 (GATv2Conv di semua lapis pada Enrollment dan edge baliknya) memberi AP validasi tertinggi pada pencarian operator. Pada ablation cutoff 20%, menghapus hubungan langsung ke asesmen menaikkan AP ketika ringkasan asesmen masih tersedia. Pada threshold tertentu, kenaikan AP juga dapat disertai lebih banyak peringatan keliru. Karena itu, kami membaca AP bersama precision, recall, dan perubahan prediksi per pendaftaran. EduGuard dievaluasi secara retrospektif pada OULAD. Penerapan di UNESA memerlukan data dan evaluasi tersendiri.
