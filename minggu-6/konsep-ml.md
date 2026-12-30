# Konsep Dasar Machine Learning (ﾉ◕ヮ◕)ﾉ*:･ﾟ✧

Rangkuman konsep-konsep dasar *machine learning* dengan bahasa sendiri sebagai fondasi sebelum masuk ke pemodelan dan evaluasi di minggu 6.

---

### Supervised vs Unsupervised
Perbedaan paling gampang di antara keduanya ada pada **label** (kunci jawaban) di dalam data.

- ***Supervised learning***: kita melatih model menggunakan data yang sudah punya kunci jawaban. Model diminta belajar memetakan hubungan antara input dan output agar nanti bisa menebak jawaban untuk data baru. Contohnya seperti menebak harga rumah dari luas tanahnya, atau membedakan email spam dan bukan spam.
- ***Unsupervised learning***: data yang diberikan tidak punya label sama sekali. Model diminta mencari pola, struktur, atau kelompok tersembunyi di dalam data secara mandiri. Contohnya mengelompokkan pelanggan *e-commerce* berdasarkan kebiasaan belanja (*clustering*) agar tim marketing bisa bikin promo yang lebih tepat sasaran. (・ω・)ノ

### Fitur & Target
Dalam *machine learning* (terutama *supervised learning*), data biasanya dibagi menjadi dua peran:

- **Fitur (*Features*, sering disimbolkan `X`)**: informasi atau petunjuk yang kita kasih ke model untuk membuat tebakan. Misalnya untuk menebak harga rumah, fiturnya bisa berupa luas bangunan, jumlah kamar, lokasi, dan usia rumah.
- **Target (*Label*, sering disimbolkan `y`)**: jawaban akhir yang ingin diprediksi oleh model. Dalam contoh rumah tadi, targetnya adalah **harga rumah**.

Singkatnya, fitur adalah "bahan pertimbangan", sedangkan target adalah "hal yang mau ditebak".

### Regresi vs Klasifikasi
Keduanya adalah dua jenis tugas utama di dalam *supervised learning*, dibedakan dari bentuk target yang mau diprediksi:

- **Regresi**: targetnya berupa **angka kontinu** (bisa diukur atau berada di rentang nilai tertentu). Contohnya memprediksi suhu besok (29,5 °C), harga rumah (Rp850 juta), atau jumlah penjualan bulan depan.
- **Klasifikasi**: targetnya berupa **kategori atau kelas**. Contohnya menebak apakah transaksi itu *fraud* atau normal (2 kelas / biner), atau mengelompokkan gambar menjadi kucing, anjing, atau burung (banyak kelas / *multiclass*). (っ˘ڡ˘ς)

### Train/Test Split
*Train/test split* adalah membagi dataset menjadi dua bagian: data latih (*training set*) dan data uji (*test set*). Biasanya porsinya sekitar 80% untuk *training* dan 20% untuk *testing*.

Tujuannya supaya kita bisa menilai kemampuan model secara jujur. *Training set* dipakai model untuk belajar pola, sedangkan *test set* disembunyikan dulu dan baru dipakai saat evaluasi akhir. Ibaratnya, kita tidak mungkin menguji murid pakai soal yang persis sama dengan soal latihan—kita butuh soal ujian baru untuk tahu apakah dia benar-benar paham atau cuma menghafal.

### Overfitting vs Underfitting
Dua masalah klasik saat melatih model *machine learning*:

- ***Overfitting***: model terlalu "menghafal" data latih sampai *noise* atau detail kecil yang tidak penting ikut diingat. Akibatnya, skor di data latih tinggi banget, tapi saat ketemu data baru (*test set*) performanya langsung jeblok.
- ***Underfitting***: model terlalu sederhana sehingga gagal menangkap pola penting di dalam data. Akibatnya, skor di data latih maupun data uji sama-sama jelek.

Target kita adalah mencari titik tengah (*good fit*), di mana model cukup pintar untuk memahami pola umum data tanpa ikut menghafal *noise*-nya.

### Data Leakage
*Data leakage* (kebocoran data) terjadi ketika informasi dari masa depan atau dari *test set* tidak sengaja "bocor" masuk ke proses pelatihan model. Hal ini membuat skor evaluasi model terlihat sangat bagus di atas kertas, padahal saat dipakai di dunia nyata performanya buruk.

Contoh sederhananya adalah melakukan *feature scaling* (menghitung rata-rata dan standar deviasi) atau mengisi nilai kosong pada seluruh dataset **sebelum** dibagi menjadi *train* dan *test*. Aturan amannya: selalu lakukan *train/test split* dulu, lalu semua proses belajar (*fit*) hanya boleh melihat *training set*.

### Baseline Model
*Baseline model* adalah model paling sederhana yang kita bangun pertama kali sebagai **patokan awal**. Misalnya untuk tugas klasifikasi kita bisa mulai dengan menebak kelas yang paling sering muncul (*dummy classifier*), atau untuk regresi cukup menebak nilai rata-rata target.

Model ini tidak dibuat untuk jadi hasil akhir, melainkan sebagai tolok ukur. Kalau model yang lebih rumit (seperti *Random Forest* atau *neural network*) nanti ternyata skornya tidak lebih baik dari *baseline*, berarti ada yang salah di data, fitur, atau cara kita melatih model tersebut. ( •̀ ω •́ )✧
