# Proyek Analisis Data: Bike Sharing Dataset 🚲

## Nama
Lutfi Agisna

## Deskripsi Proyek
Proyek ini merupakan bagian dari tugas analisis data yang bertujuan untuk mengeksplorasi pola penyewaan sepeda berdasarkan berbagai faktor eksternal. Fokus utama analisis ini adalah memahami bagaimana suhu udara, kondisi cuaca, serta pergantian musim memengaruhi volume penyewaan harian. Hasil analisis ini kemudian dituangkan ke dalam dashboard interaktif untuk mempermudah pengambilan keputusan operasional.

## Pertanyaan Bisnis
1. Bagaimana pengaruh kondisi suhu dan cuaca terhadap jumlah penyewaan sepeda?
2. Pada musim apa jumlah penyewaan mencapai tingkat tertinggi dan terendah?
3. Pada setiap musim, pada hari apa saja rata-rata jumlah penyewaan mencapai tingkat tertinggi dan terendah?

## Insight
*   **Suhu dan Cuaca**: Terdapat korelasi positif yang sangat kuat antara suhu udara dan jumlah penyewaan; semakin hangat suhu, semakin tinggi minat menyewa sepeda. Kondisi cuaca cerah bertindak sebagai katalis utama, sementara cuaca buruk (hujan/salju) menjadi hambatan signifikan yang menurunkan jumlah penyewaan secara drastis.
*   **Performa Musiman**: Musim **Fall (Musim Gugur)** mencatat angka penyewaan tertinggi secara rata-rata, sedangkan musim **Springer (Musim Semi)** mencatat performa terendah.
*   **Dinamika Harian**: Terjadi pergeseran perilaku pengguna di mana pada musim ramai (Fall/Springer) penyewaan didominasi oleh komuter pada hari kerja, sedangkan pada musim Summer/Winter puncak penyewaan bergeser ke hari Sabtu untuk aktivitas rekreasi.

## Struktur Direktori
- **dashboard/**: Berisi file utama `dashboard.py` untuk menjalankan aplikasi Streamlit dan dataset yang telah diproses.
- **data/**: Berisi dataset mentah (Bike Sharing Dataset).
- **notebook.ipynb**: File Jupyter Notebook yang mencakup seluruh proses dari *Data Wrangling*, *EDA*, hingga *Visualization*.
- **requirements.txt**: Daftar pustaka (library) Python yang dibutuhkan (Pandas, Matplotlib, Seaborn, Streamlit).
- **README.md**: Dokumentasi lengkap proyek.

## Fitur Dashboard
*   **Filter Rentang Waktu**: Pengguna dapat memilih periode spesifik melalui sidebar untuk memantau performa bisnis di waktu tertentu.
*   **High-Level Metrics**: Menampilkan total penyewaan, rata-rata harian, dan musim puncak secara *real-time* berdasarkan filter.
*   **Analisis Lingkungan**: Visualisasi interaktif menggunakan `regplot` untuk melihat tren linear suhu dan `boxplot` untuk distribusi cuaca.
*   **Analisis Tren & Hari**: Grafik batang yang membandingkan performa antar musim dan pola harian (Senin-Minggu) di setiap musim.
*   **Interactive Insights**: Penjelasan ringkas mengenai temuan data yang disajikan dalam komponen *expander*.

## Cara Menjalankan Dashboard (Lokal)
1. **Instal Library yang Dibutuhkan**:
   ```bash
   pip install pandas matplotlib seaborn streamlit
2. **Jalankan Aplikasi**
  ```bash
  streamlit run dashboard.py