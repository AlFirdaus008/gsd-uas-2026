# EduGuard

EduGuard adalah proyek UAS Graf Sains Data di Universitas Negeri Surabaya. Dengan data OULAD, kami memperkirakan risiko gagal atau mengundurkan diri pada setiap pendaftaran mata kuliah yang masih aktif.

Satu pendaftaran diwakili oleh busur `Enrollment` yang menghubungkan mahasiswa dengan penyelenggaraan mata kuliah. Model memberi skor risiko pada busur tersebut. Kelas berisiko mencakup `Fail` dan `Withdrawn`, sedangkan kelas lainnya mencakup `Pass` dan `Distinction`.

## Langkah kerja

1. Siapkan tujuh CSV OULAD dan cocokkan hasil eksplorasi dengan notebook terbaru dari tim.
2. Bagi data berdasarkan periode dan pastikan satu mahasiswa hanya muncul di satu kelompok. Periksa kapan label akhir tersedia sebelum menentukan batas klaim evaluasi.
3. Mulai dari cutoff 20% durasi penyelenggaraan. Pilih pendaftaran aktif, hitung aktivitas yang sudah tercatat, dan simpan label terpisah dari fitur. Jumlah tugas yang sudah dikumpulkan masuk ke fitur utama. Penggunaan skor tugas diuji terpisah karena tanggal pengumumannya belum diketahui.
4. Bangun graf heterogen dan bandingkan Logistic Regression dengan satu HGT pada pendaftaran yang sama. Pilih model dan ambang dari validasi sebelum mengevaluasi data uji.
5. Setelah percobaan awal bisa dijalankan ulang, lanjutkan ke cutoff 10% dan 30% serta konfigurasi lain sesuai rancangan di Project Overview.

## Dokumen

- [Proposal UAS](GSD-Proposal.docx)
- [Project Overview](PROJECT_OVERVIEW.md)
- [Notebook EDA](notebooks/01_EduGuard_EDA_dan_Preprocessing.ipynb)
- [Notebook Konstruksi Graf E05](notebooks/02_EduGuard_Konstruksi_Graf.ipynb)
- [Notebook HGT A1](notebooks/04_EduGuard_HGT.ipynb)
- [Notebook HeteroConv B1 O0](notebooks/05_EduGuard_HeteroConv_B1.ipynb)
- [Notebook Hybrid C2 O0](notebooks/06_EduGuard_Hybrid_C2.ipynb)
- [Notebook HeteroConv B2 O0](notebooks/07_EduGuard_HeteroConv_B2.ipynb)
- [Notebook HGT A2](notebooks/08_EduGuard_HGT_A2.ipynb)
- [Notebook HeteroConv B3 O0](notebooks/09_EduGuard_HeteroConv_B3.ipynb)
- [Notebook HGT A3](notebooks/10_EduGuard_HGT_A3.ipynb)
- [Notebook Hybrid C3 O0](notebooks/11_EduGuard_Hybrid_C3.ipynb)
- [Notebook HeteroConv B4 O0](notebooks/12_EduGuard_HeteroConv_B4.ipynb)
- [Notebook HGT A4](notebooks/13_EduGuard_HGT_A4.ipynb)
- [Notebook Hybrid C4 O0](notebooks/14_EduGuard_Hybrid_C4.ipynb)

CSV OULAD ditempatkan di `data/raw/oulad/`. Grafik EDA tersimpan di `outputs/figures/`.
