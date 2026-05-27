# AI Dominant Color Identifier (K-Means Clustering)

Dibuat oleh:
- Nama: Hamdan Arif
- NPM: 140810240055
- Dibantu oleh Antigravity and Gemini
---
![Web Application Mockup](mockup.png)
Sebuah website interaktif berbasis **Streamlit (Python)** untuk mengidentifikasi dan membuat palet warna dominan dari sebuah gambar menggunakan algoritma **K-Means Clustering** (Unsupervised Machine Learning). 

Proyek ini dibuat untuk memenuhi tugas Praktikum AI topik clustering.

---

## Fitur Utama
1. **Ekstraksi Warna Dominan:** Menggunakan model K-Means dari `scikit-learn` untuk mengelompokkan warna piksel gambar ke dalam $k$ klaster.
2. **Kustomisasi Jumlah Warna:** Pengguna dapat menentukan jumlah warna dominan (nilai $k$) dari 2 hingga 12 melalui slider interaktif (default: 5).
3. **Kartu Kombinasi Gambar + Palet:** Menampilkan gambar asli dengan strip warna dominan di bagian bawah (seperti palet warna profesional). Kartu ini juga dapat diunduh sebagai file PNG.
4. **Copy Hex Code Interaktif:** Menyediakan list kartu warna dengan tombol "Copy Hex" interaktif yang menyalin kode warna langsung ke clipboard.

---

## Struktur File
* `app.py` - Script utama aplikasi Streamlit (berisi algoritma clustering, rendering UI, dan visualisasi).
* `requirements.txt` - File dependensi library Python yang diperlukan.
* `README.md` - Petunjuk penggunaan ini.

---

## Cara Menjalankan Aplikasi di Komputer Anda

Ikuti langkah-langkah di bawah ini untuk menjalankan aplikasi:

### Langkah 1: Persiapan
Pastikan Anda sudah menginstal **Python** (versi 3.8 ke atas) di komputer Anda.

### Langkah 2: Buka Terminal / Command Prompt
Buka Terminal (Mac/Linux) atau Command Prompt/PowerShell (Windows) lalu masuk ke folder project ini:
```bash
cd /path/ke/ColorIdentifierWeb
```

### Langkah 3: Membuat dan Mengaktifkan Virtual Environment (Opsional tapi Direkomendasikan)
Gunakan *virtual environment* agar dependensi project ini tidak tercampur dengan library lain di komputer Anda.

* **Windows:**
  ```powershell
  python -m venv .venv
  .venv\Scripts\activate.ps1
  ```
* **Mac/Linux:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

*Setelah aktif, Anda akan melihat tanda `(.venv)` di sebelah kiri prompt terminal Anda.*

### Langkah 4: Install Dependensi
Jalankan perintah berikut untuk menginstal semua library pendukung yang didefinisikan di `requirements.txt`:
```bash
pip install -r requirements.txt
```

### Langkah 5: Jalankan Aplikasi Streamlit
Jalankan server Streamlit dengan perintah berikut:
```bash
streamlit run app.py
```

Setelah itu, browser Anda akan otomatis terbuka dan memuat aplikasi di alamat:
👉 **http://localhost:8501**
