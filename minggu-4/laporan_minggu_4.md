# Laporan Minggu 4 — Divisi AI Engineer

## 1. Ringkasan Materi yang Dipelajari Minggu Ini

Pada minggu keempat ini, fokus pembelajaran adalah **Visualisasi Data & Exploratory Data Analysis (EDA)** untuk mengubah data mentah maupun data bersih menjadi grafik yang informatif dan mudah dipahami:

- **Matplotlib (`01-matplotlib.ipynb`)**: Mempelajari pendekatan *object-oriented* (`fig, ax = plt.subplots()`) untuk membangun berbagai jenis grafik dasar (*line plot*, *horizontal bar chart*, *histogram*, *boxplot*, *pie chart*), menyusun *dashboard* multi-panel (`dashboard.png`), hingga membuat *3D surface plot* untuk memvisualisasikan *cost function* dan jalur optimasi.
- **Seaborn (`02-seaborn.ipynb`)**: Mempelajari visualisasi data statistik tingkat lanjut yang terintegrasi dengan Pandas dan Matplotlib, mencakup *KDE plot*, perbandingan *boxplot* & *violin plot*, *count plot*, *bar plot* dengan *error bar*, *scatter plot* dengan pemisahan `hue`, *line plot* tren, *heatmap* korelasi, serta *pairplot* multi-variabel.
- **Exploratory Data Analysis Lengkap (`03-eda.ipynb`)**: Menerapkan seluruh teknik visualisasi pada dataset bersih Formula 1 (`data/clean.csv`, 27.670 baris × 26 kolom) melalui 13 grafik—meliputi gambaran umum, analisis univariat (numerik & kategori), analisis bivariat & multivariat, evaluasi *outlier* dan anomali `grid == 0`, serta perumusan 5 *insight* utama dan 3 hipotesis *machine learning*.
- **Laporan EDA Satu Halaman (`laporan-eda-f1.pdf`)**: Menyusun ringkasan eksekutif satu halaman bergaya paper akademik (arXiv) untuk pembaca non-teknis berisi 3 grafik paling berdampak, *insight* utama, tabel metrik ringkas, dan 3 rekomendasi strategis tanpa perlu membaca kode.

## 2. Tabel Progres Tugas Minggu 4

| Bagian | Deskripsi Tugas | Link | Status | Kendala | Solusi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bagian A** | Latihan Matplotlib & Dashboard Multi-Panel | [01-matplotlib.ipynb](https://www.google.com/search?q=.%2F01-matplotlib.ipynb) ([dashboard.png](https://www.google.com/search?q=.%2Fdashboard.png)) | Selesai | Penyesuaian tata letak panel pada *subplots* agar judul dan label tidak bertabrakan. | Menggunakan parameter `layout='constrained'` dan mengatur `figsize` secara proporsional. |
| **Bagian B** | Latihan Visualisasi Statistik dengan Seaborn | [02-seaborn.ipynb](https://www.google.com/search?q=.%2F02-seaborn.ipynb) | Selesai | Memahami perbedaan kebutuhan sumbu `x`/`y` antara `countplot` dan `barplot`. | Menggunakan `countplot` untuk frekuensi kategori dan `barplot` untuk agregasi nilai numerik. |
| **Bagian C** | EDA Lengkap Dataset Formula 1 (13 Grafik + Insight & Hipotesis ML) | [03-eda.ipynb](https://www.google.com/search?q=.%2F03-eda.ipynb) | Selesai | Label kategori bertumpuk pada `driver_nationality` dan `constructor_name`, serta anomali `grid == 0` di *heatmap*. | Membatasi ke Top 10 dengan *bar chart* horizontal, memfilter `grid > 0` pada *scatter plot*, dan mencatat `grid == 0` untuk ditangani saat *modeling*. |
| **Bagian D** | Laporan EDA Satu Halaman untuk Pembaca Non-Teknis | [laporan-eda-f1.pdf](https://www.google.com/search?q=.%2Flaporan-eda-f1.pdf) | Selesai | Menjaga 3 grafik, tabel metrik, *insight*, dan rekomendasi tetap terbaca jelas dan pas di satu halaman A4. | Menggunakan tata letak dua kolom bergaya paper arXiv dengan grafik beranotasi langsung dan bahasa non-teknis. |

## 3. 3 Hal yang Paling Sulit & Cara Mengatasinya

Tidak ada kendala atau hal yang terlalu sulit selama pengerjaan minggu ketiga; seluruh materi dan tugas dapat diselesaikan dengan lancar.

## 4. Target Belajar Minggu ke-5

Fokus utama minggu ke-5 adalah **memahami konsep matematika & statistik yang menjadi dasar cara kerja model *machine learning*, dengan cara mempraktikkannya langsung di Python (bukan hafalan rumus)**:

- **Aljabar Linear Praktis**: Mempraktikkan operasi vektor, *dot product*, perkalian matriks, dan proyeksi menggunakan NumPy untuk memahami bagaimana data fitur dan bobot model dihitung.
- **Kalkulus & Optimasi**: Mensimulasikan konsep turunan (*gradient*) dan algoritma *gradient descent* langsung di Python untuk melihat bagaimana model memperkecil *loss/error* secara iteratif.
- **Probabilitas & Statistik Inferensial**: Mempraktikkan distribusi probabilitas, probabilitas bersyarat (*Bayes*), korelasi, serta pengujian hipotesis sederhana menggunakan `NumPy`/`SciPy` sebagai fondasi evaluasi model *machine learning*.