# 📊 Analisis Performa Penjualan E-Commerce

## 🧑‍💻 Deskripsi Proyek

Proyek ini bertujuan untuk menganalisis performa penjualan pada sebuah platform e-commerce menggunakan teknik analisis data dan visualisasi. Analisis dilakukan untuk membantu perusahaan dalam mengambil keputusan bisnis berbasis data.

---

## ❓ Business Question

Beberapa pertanyaan bisnis yang ingin dijawab:

1. Apakah harga tinggi mempengaruhi rendahnya volume penjualan?
2. Siapa pelanggan terbaik berdasarkan perilaku transaksi?
3. Kategori produk mana yang paling efisien dalam penggunaan anggaran iklan?
4. Apakah peningkatan anggaran iklan berpengaruh terhadap total penjualan?

---

## 🧹 Data Wrangling

Langkah pembersihan data yang dilakukan:

* Menghapus data dengan `Price_Per_Unit <= 0`
* Mengubah format kolom `Order_Date` menjadi tipe datetime
* Normalisasi nama kolom agar konsisten

---

## 📊 Analisis & Visualisasi

### 1. Underperformer Product

* Mengidentifikasi produk dengan harga tinggi tetapi jumlah penjualan rendah
* Visualisasi menggunakan **Scatter Plot**
* Sumbu X: Price_Per_Unit
* Sumbu Y: Quantity

📌 Insight:
Produk dengan harga tinggi cenderung memiliki jumlah penjualan yang lebih rendah. Hal ini menunjukkan bahwa harga dapat menjadi penghambat utama dalam penjualan.

---

### 2. RFM Analysis (Recency, Frequency, Monetary)

* Recency: Seberapa baru pelanggan melakukan transaksi
* Frequency: Seberapa sering pelanggan bertransaksi
* Monetary: Total pengeluaran pelanggan

📌 Insight:

* Pelanggan dengan skor RFM tinggi merupakan pelanggan loyal
* Pelanggan ini berpotensi untuk diberikan promo atau voucher khusus

---

### 3. Analisis Efisiensi Kategori

* Membandingkan total penjualan dengan anggaran iklan
* Visualisasi menggunakan **Bar Chart Horizontal**

📌 Insight:

* Beberapa kategori memiliki biaya iklan tinggi namun penjualan rendah (tidak efisien)
* Kategori dengan rasio tinggi lebih optimal untuk difokuskan

---

### 4. Uji Hipotesis (Iklan)

* Membandingkan rata-rata penjualan antara:

  * Iklan tinggi
  * Iklan rendah

📌 Insight:

* Rata-rata penjualan pada kelompok dengan iklan tinggi lebih besar
* Menunjukkan bahwa iklan memiliki pengaruh terhadap peningkatan penjualan

---

### 5. Regresi Linear

* Menganalisis hubungan antara `Ad_Budget` dan `Total_Sales`

📌 Insight:

* Koefisien positif menunjukkan bahwa peningkatan anggaran iklan meningkatkan penjualan
* Nilai R² menunjukkan seberapa kuat hubungan antara kedua variabel

---

## 💡 Recommendation

Berdasarkan analisis:

1. Menyesuaikan harga produk yang terlalu tinggi agar lebih kompetitif
2. Memberikan reward atau voucher kepada pelanggan dengan skor RFM tinggi
3. Mengurangi anggaran iklan pada kategori yang tidak efisien
4. Meningkatkan investasi iklan pada kategori yang memberikan hasil tinggi

---

## 🛠️ Tools & Library

* Python
* Pandas
* Matplotlib
* Seaborn
* Scikit-learn

---

## 📁 Dataset

Dataset yang digunakan:

```
data_praktikum_analisis_data.csv
```

---

## 🚀 Cara Menjalankan Program

1. Install library:

```
pip install pandas matplotlib seaborn scikit-learn
```

2. Jalankan program:

```
python analisis.py
```

---

## 📌 Catatan

* Program menghasilkan beberapa visualisasi:

  * Scatter Plot
  * Heatmap
  * Bar Chart
  * Grafik Regresi
* Grafik digunakan sebagai dasar analisis dan pengambilan keputusan

---

## 👨‍🎓 Kesimpulan

Analisis menunjukkan bahwa harga, perilaku pelanggan, dan anggaran iklan memiliki pengaruh signifikan terhadap performa penjualan. Dengan strategi yang tepat, perusahaan dapat meningkatkan efisiensi dan profitabilitas.

---

## 🖼️ Output Visualisasi

### Figure 1
![Bar](images/Figure_1.png)

### Figure 2
![Bar](images/Figure_2.png)

### Figure 3
![Bar](images/Figure_3.png)

### Figure 4
![Bar](images/Figure_4.png)

### Figure 5
![Bar](images/Figure_5.png)
