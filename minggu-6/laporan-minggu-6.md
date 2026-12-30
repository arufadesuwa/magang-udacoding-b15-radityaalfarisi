# Laporan Minggu 6 — Divisi AI Engineer

## 1. Ringkasan Materi yang Dipelajari Minggu Ini

Pada minggu keenam ini, fokus pembelajaran adalah **Membangun dan mengevaluasi model *machine learning* pertama (*supervised learning*)** menggunakan `scikit-learn`:

- **Konsep Dasar ML (`konsep-ml.md`)**: Menjelaskan dengan bahasa sendiri perbedaan *supervised* vs *unsupervised learning*, fitur & target, regresi vs klasifikasi, *train/test split*, *overfitting* vs *underfitting*, *data leakage*, dan *baseline model*.
- **Regresi (`01-regresi.ipynb`)**: Memodelkan prediksi harga rumah menggunakan dataset **California Housing** (`fetch_california_housing`), melakukan *train/test split* & *scaling* (`StandardScaler`), membandingkan 4 model (*Baseline*, *Linear Regression*, *Decision Tree*, dan *Random Forest*), mengevaluasi metrik `MAE` (beserta artinya dalam satuan dolar asli), `RMSE`, dan `R²`, membuat plot prediksi vs aktual & residual, membandingkan skor *train* vs *test* untuk mendeteksi *overfitting*, lalu menyimpan model terbaik dengan `joblib`.
- **Klasifikasi (`02-klasifikasi.ipynb`)**: Memodelkan prediksi keselamatan penumpang pada dataset **Titanic** (`sns.load_dataset('titanic')`), menangani *missing value* & *encoding* kategori (`OneHotEncoder`) di dalam `ColumnTransformer` + `Pipeline`, membandingkan 5 model (*Baseline*, *Logistic Regression*, *KNN*, *Decision Tree*, dan *Random Forest*), mengevaluasi `Accuracy`, `Precision`, `Recall`, `F1`, *confusion matrix*, `ROC-AUC`, menjelaskan kapan *recall* lebih penting dari *accuracy*, menganalisis *feature importance* dari *Random Forest*, membandingkan skor *train* vs *test*, lalu menyimpan *pipeline* model terbaik dengan `joblib`.

---

## 2. Tabel Progres Tugas Minggu 6

| Bagian | Deskripsi Tugas | Link | Status | Kendala | Solusi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bagian A** | Konsep Dasar Machine Learning | [konsep-ml.md](./konsep-ml.md) | Selesai | Merangkum banyak istilah baru agar tetap ringkas dan mudah dipahami. | Menjelaskan tiap konsep menggunakan analogi sederhana dan contoh nyata. |
| **Bagian B** | Regresi (California Housing) | [01-regresi.ipynb](./01-regresi.ipynb) | Selesai | Menafsirkan nilai `MAE` ke satuan harga rumah asli. | Mengalikan `MAE` dengan `$100.000` sesuai dokumentasi target `MedHouseVal`. |
| **Bagian C** | Klasifikasi (Titanic) | [02-klasifikasi.ipynb](./02-klasifikasi.ipynb) | Selesai | Adanya *missing value*, kolom kategori, dan risiko *data leakage*. | Membungkus `SimpleImputer`, `StandardScaler`, dan `OneHotEncoder` dalam `ColumnTransformer` + `Pipeline`. |
| **Bagian D** | Perbandingan *Train* vs *Test* & Simpan Model | [01-regresi.ipynb](./01-regresi.ipynb) & [02-klasifikasi.ipynb](./02-klasifikasi.ipynb) | Selesai | Membedakan model yang *overfitting* dari hasil evaluasi biasa. | Membuat tabel selisih (`Gap`) antara metrik *train* dan *test*, lalu menyimpan model terbaik dengan `joblib`. |

---

## 3. 3 Hal yang Paling Sulit & Cara Mengatasinya

Tidak ada kendala atau hal yang terlalu sulit selama pengerjaan minggu keenam; seluruh materi dan tugas dapat diselesaikan dengan lancar.

---

## 4. Target Belajar Minggu ke-7

Fokus minggu ke-7 adalah **Membuat model yang lebih andal dan siap produksi**:
- **Pipeline yang rapi**: Memproses data secara terstruktur menggunakan `Pipeline` agar alur kerja bersih dan bebas *data leakage*.
- **Cross-validation**: Menguji performa model secara lebih stabil dan akurat menggunakan *cross-validation* (bukan hanya satu kali *split*).
- **Hyperparameter tuning**: Melakukan *tuning hyperparameter* untuk mencari konfigurasi model terbaik dan menekan *overfitting*.
- **Unsupervised learning**: Mengenal konsep dan penerapan dasar *unsupervised learning*.

---
