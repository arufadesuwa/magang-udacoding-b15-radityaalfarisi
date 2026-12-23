# Rangkuman Matematika untuk Machine Learning (ﾉ◕ヮ◕)ﾉ*:･ﾟ✧

Rangkuman singkat mengenai kegunaan tiap konsep **aljabar linear**, **kalkulus**, dan **probabilitas & statistik** yang sudah dipelajari di minggu 5 dalam dunia *machine learning*.

---

## Bagian A — Aljabar Linear

### Vektor & Matriks
Vektor dipakai untuk merepresentasikan satu data beserta fitur-fiturnya (misalnya satu rumah dengan luas, kamar, dan usia), sedangkan matriks menyimpan seluruh dataset dalam satu struktur tabel angka. Hampir semua *library* ML menerima input dan melakukan komputasi dalam bentuk vektor atau matriks agar pemrosesan jauh lebih cepat. (・ω・)ノ

### Perkalian Titik (*Dot Product*)
*Dot product* adalah inti dari perhitungan skor linear pada model seperti regresi linear, *logistic regression*, dan setiap neuron pada *neural network*. Operasi ini mengalikan setiap fitur dengan bobotnya lalu menjumlahkannya menjadi satu nilai prediksi atau *logit*.

### Perkalian Matriks
Perkalian matriks memungkinkan model menghitung prediksi untuk ribuan data sekaligus dalam satu langkah (*batch processing*), bukan satu per satu memakai *loop*. Pada *deep learning*, setiap *layer* jaringan saraf pada dasarnya adalah rangkaian perkalian matriks antara input dan bobot (*weights*).

### Transpose Matriks
Transpose dipakai untuk menyesuaikan dimensi matriks agar bisa dikalikan dengan benar, terutama saat menghitung gradien (*backpropagation*) dan *Normal Equation* $(X^T X)^{-1} X^T y$. Di selain itu, transpose juga sering digunakan untuk membentuk matriks korelasi atau kovarians antar fitur.

### Matriks Identitas & Invers
Matriks invers dipakai untuk mencari solusi analitik langsung pada regresi linear skala kecil lewat *Normal Equation* tanpa perlu iterasi. Sementara itu, matriks identitas berperan penting sebagai elemen netral dalam berbagai teknik regularisasi (seperti *Ridge Regression* yang menambahkan $\lambda I$) agar matriks menjadi stabil dan bisa diinvers.

### Norma Vektor
Norma L1 dan L2 dipakai dalam **regularisasi** (*Lasso* dan *Ridge*) untuk mencegah model *overfitting* dengan cara membatasi besar bobot. Norma L2 juga digunakan untuk menghitung jarak Euclidean (misalnya di algoritma K-Nearest Neighbors dan K-Means) serta menormalisasi vektor pada *cosine similarity*.

### *Cosine Similarity*
*Cosine similarity* dipakai untuk mengukur kemiripan dua teks, dokumen, atau *embedding* berdasarkan arah vektornya tanpa terpengaruh panjang dokumen. Konsep ini menjadi tulang punggung sistem pencarian semantik, rekomendasi konten, hingga perbandingan *embedding* di LLM.

---

## Bagian B — Kalkulus & Gradient Descent

### Turunan (*Derivative*)
Turunan dipakai untuk mengetahui seberapa besar dan ke arah mana nilai error (*loss*) berubah jika satu parameter model diubah sedikit. Informasi kemiringan ini memberi petunjuk apakah bobot harus dinaikkan atau diturunkan agar performa model membaik. (っ˘ڡ˘ς)

### Gradien (*Gradient*)
Karena model ML biasanya punya banyak parameter (dari puluhan hingga miliaran bobot), kita memakai gradien yang berisi turunan parsial terhadap setiap parameter. Gradien menunjuk ke arah kenaikan *loss* paling cepat, sehingga arah sebaliknya adalah jalur terbaik untuk menurunkan error.

### *Gradient Descent*
*Gradient descent* dipakai untuk melatih hampir semua model *machine learning*, mulai dari regresi linear, *logistic regression*, hingga *neural network* modern. Algoritma ini memperbarui bobot `w` dan bias `b` secara bertahap sedikit demi sedikit sampai nilai *loss* mencapai titik minimum.

### *Learning Rate*
*Learning rate* menentukan seberapa besar langkah pembaruan bobot pada setiap iterasi *gradient descent*. Nilai yang terlalu kecil membuat proses *training* sangat lambat, sedangkan nilai yang terlalu besar membuat *loss* berosilasi atau justru meledak (divergen).

---

## Bagian C — Probabilitas & Statistik

### Probabilitas Dasar & Bersyarat
Probabilitas dipakai untuk memodelkan ketidakpastian pada prediksi, misalnya model klasifikasi mengeluarkan peluang `0.85` bahwa sebuah gambar adalah kucing. Probabilitas bersyarat $P(y \mid X)$ menjadi dasar hampir semua model *supervised learning* yang memprediksi target `y` jika diberikan fitur `X`. (ﾉ´ヮ`)ﾉ*: ･ﾟ

### Teorema Bayes
Teorema Bayes dipakai langsung pada algoritma **Naive Bayes** untuk tugas klasifikasi teks seperti deteksi spam dan analisis sentimen. Selain itu, konsep *update* keyakinan dari data baru ini juga menjadi fondasi *Bayesian optimization* untuk mencari *hyperparameter* terbaik.

### Distribusi Probabilitas (Normal, Binomial, Uniform)
Distribusi probabilitas dipakai untuk memahami bentuk sebaran data, mendeteksi *outlier*, serta menentukan asumsi *loss* atau inisialisasi bobot di *neural network*. Distribusi normal sering muncul pada error prediksi, binomial pada tugas klasifikasi biner ya/tidak, dan uniform saat melakukan *random sampling* atau *random search* *hyperparameter*.

### Mean, Varians & Standar Deviasi
Mean dan standar deviasi dipakai saat **feature scaling** (*standardization* / *Z-score*) agar semua fitur berada pada skala yang sebanding sehingga *gradient descent* konvergen lebih cepat. Varians dan standar deviasi juga dipakai untuk membaca seberapa menyebar data atau seberapa konsisten skor evaluasi model di berbagai percobaan.

### Korelasi vs Kausalitas
Korelasi dipakai saat eksplorasi data (EDA) dan seleksi fitur untuk melihat fitur mana yang berhubungan erat dengan target atau saling duplikat (*multicollinearity*). Namun, di ML kita harus hati-hati karena korelasi tinggi tidak otomatis berarti sebab-akibat, sehingga keputusan bisnis atau intervensi tetap membutuhkan analisis kausalitas.

### Sampling, *Central Limit Theorem* & *Train/Test Split*
Prinsip sampling memastikan data latih (*train*) dan data uji (*test*) yang diambil secara acak benar-benar mewakili populasi data di dunia nyata. Sementara itu, *Central Limit Theorem* menjamin rata-rata metrik dari banyak percobaan atau *k-fold cross-validation* akan stabil dan mendekati distribusi normal.

### Uji Hipotesis (*t-test*) & *p-value*
Uji hipotesis dan *p-value* dipakai untuk memastikan apakah peningkatan performa model baru dibanding model lama benar-benar nyata atau cuma kebetulan karena variasi data. Konsep ini juga menjadi standar dalam **A/B testing** di industri untuk memutuskan fitur atau model mana yang layak dirilis ke pengguna. ( •̀ ω •́ )✧
