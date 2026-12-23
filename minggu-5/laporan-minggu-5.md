g# Laporan Minggu 5 — Divisi AI Engineer

## 1. Ringkasan Materi yang Dipelajari Minggu Ini

Pada minggu kelima ini, fokus pembelajaran adalah **Matematika untuk Machine Learning** sebagai fondasi sebelum membangun model ML:

- **Aljabar Linear (`01-aljabar-linear.ipynb`)**: Mempelajari vektor & matriks, perkalian titik (*dot product*), perkalian matriks, transpose, matriks identitas & invers, serta norma vektor (L1, L2, L∞). Diterapkan pada contoh nyata menghitung kemiripan 2 kalimat (*cosine similarity*) dan prediksi harga rumah dengan bobot linear `y = Xw`.
- **Kalkulus & Gradient Descent (`02-kalkulus-gradient-descent.ipynb`)**: Mempelajari intuisi turunan sebagai kemiringan kurva, gradien pada fungsi multi-variabel, implementasi *gradient descent* dari nol dengan NumPy untuk mencari parameter `w` dan `b` pada regresi linear sederhana, plot penurunan *loss* (MSE), serta perbandingan 3 *learning rate* berbeda.
- **Probabilitas & Statistik (`03-probabilitas-statistik.ipynb`)**: Mempelajari probabilitas dasar, probabilitas bersyarat & teorema Bayes (contoh deteksi spam), simulasi distribusi normal/binomial/uniform beserta histogram, mean/varians/standar deviasi, korelasi vs kausalitas, *sampling* & *Central Limit Theorem* (serta kaitannya dengan *train/test split*), dan uji hipotesis (*t-test* dengan `scipy.stats`) beserta cara membaca *p-value*.
- **Rangkuman Matematika (`rangkuman-matematika.md`)**: Merangkum kegunaan setiap konsep aljabar linear, kalkulus, serta probabilitas & statistik dalam *machine learning*.

---

## 2. Tabel Progres Tugas Minggu 5

| Bagian | Deskripsi Tugas | Link | Status | Kendala | Solusi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bagian A** | Aljabar Linear dengan NumPy | [01-aljabar-linear.ipynb](./01-aljabar-linear.ipynb) | Selesai | Membedakan perkalian *element-wise* (`*`) dan matriks (`@`). | Mempraktikkan keduanya secara langsung dan mengecek dimensi (`shape`) tiap operasi. |
| **Bagian B** | Kalkulus & Gradient Descent dari Nol | [02-kalkulus-gradient-descent.ipynb](./02-kalkulus-gradient-descent.ipynb) | Selesai | Menentukan *learning rate* yang pas agar tidak divergen. | Menguji 3 nilai *learning rate* (`0.001`, `0.01`, `0.032`) dan membandingkan kurva *loss* pada skala log. |
| **Bagian C** | Probabilitas & Statistik | [03-probabilitas-statistik.ipynb](./03-probabilitas-statistik.ipynb) | Selesai | Paket `scipy` belum terpasang di `.venv` saat verifikasi awal. | Menambahkan catatan instalasi (`uv add scipy` / `pip install scipy`) sebelum menjalankan sel *t-test*. |
| **Bagian D** | Rangkuman Matematika untuk ML | [rangkuman-matematika.md](./rangkuman-matematika.md) | Selesai | Tidak ada kendala berarti. | Merangkum setiap konsep secara ringkas dengan fokus pada penerapannya di *machine learning*. |

---

## 3. 3 Hal yang Paling Sulit & Cara Mengatasinya

Tidak ada kendala atau hal yang terlalu sulit selama pengerjaan minggu kelima; seluruh materi dan tugas dapat diselesaikan dengan lancar.

---

## 4. Target Belajar Minggu ke-6

Fokus minggu ke-6 adalah **Membangun dan mengevaluasi model *machine learning* pertama (*supervised learning*)** dengan alur kerja yang benar:
- **Siapkan data**: Pemisahan fitur (`X`) dan target (`y`), *train/test split*, serta *preprocessing* dasar agar tidak terjadi *data leakage*.
- **Latih model**: Melatih model *supervised learning* pertama (regresi/klasifikasi) menggunakan data latih.
- **Evaluasi model**: Mengukur performa model pada data uji menggunakan metrik yang sesuai.
- **Tafsirkan hasil**: Membaca hasil evaluasi, memahami kesalahan prediksi model, dan menarik kesimpulan yang tepat.

---