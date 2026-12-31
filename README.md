# 🔍 Python Log Analyzer

**Python Log Analyzer** merupakan aplikasi berbasis Python yang dirancang untuk membaca, menganalisis, dan mendeteksi aktivitas mencurigakan pada file log sistem.

Aplikasi ini membantu pengguna memantau aktivitas sistem melalui pengelompokan tingkat log seperti INFO, WARNING, dan ERROR, mendeteksi potensi ancaman keamanan, serta menghasilkan laporan analisis dan menyimpan riwayat pemeriksaan.

**Dikembangkan oleh Tim JMK48.**

---

## ✨ Fitur Utama

### 1. Log Reader & Parser
- Membaca file log.
- Menguraikan baris log menjadi data terstruktur.
- Memisahkan baris log valid dan tidak valid.

### 2. Log Analyzer & Threat Detection
- Menghitung total log.
- Menghitung log berdasarkan level INFO, WARNING, dan ERROR.
- Memfilter log berdasarkan tanggal.
- Memfilter log berdasarkan level.
- Mencari log menggunakan kata kunci.
- Mendeteksi aktivitas mencurigakan.
- Menganalisis tingkat risiko aktivitas.

### 3. Report & History
- Menampilkan ringkasan hasil analisis.
- Mengekspor laporan ke format TXT.
- Mengekspor laporan ke format CSV.
- Menyimpan riwayat analisis dalam format JSON.
- Menampilkan riwayat analisis sebelumnya.

---

## 🛠️ Teknologi yang Digunakan

- **Python 3** — Bahasa pemrograman utama.
- **Git** — Pengelolaan versi kode.
- **GitHub** — Kolaborasi dan penyimpanan repository.
- **JSON** — Penyimpanan riwayat analisis.
- **CSV & TXT** — Format ekspor laporan.

---

## 📁 Struktur Project

```text
log-analyzer/
│
├── analyzer.py       # Analisis dan filter log
├── detector.py       # Deteksi aktivitas mencurigakan
├── history.py        # Pengelolaan riwayat analisis
├── log_reader.py     # Membaca file log
├── parser.py         # Menguraikan data log
├── report.py         # Membuat dan mengekspor laporan
├── main.py           # Program utama
│
├── logs/             # Direktori file log
├── test/             # Direktori pengujian
├── reports/          # Hasil laporan dan riwayat
│
└── README.md         # Dokumentasi project
```

---

## ⚙️ Instalasi

### 1. Clone Repository

```bash
git clone URL_REPOSITORY
```

Ganti `URL_REPOSITORY` dengan alamat repository GitHub project.

### 2. Masuk ke Direktori Project

```bash
cd log-analyzer
```

### 3. Pastikan Python Terinstal

```bash
python3 --version
```

---

## 🚀 Cara Menjalankan Aplikasi

Jalankan perintah berikut melalui terminal:

```bash
python3 main.py
```

Setelah program dijalankan, akan muncul menu utama:

```text
====================================
       PYTHON LOG ANALYZER
====================================
1. Analisis file log
2. Cari / filter log
3. Lihat riwayat analisis
0. Keluar
```

### Panduan Menu

**Menu 1 – Analisis File Log**

Digunakan untuk membaca dan menganalisis file log.

Program akan:
- Membaca file log.
- Menghitung jumlah log berdasarkan level.
- Mendeteksi aktivitas mencurigakan.
- Menampilkan ringkasan analisis.
- Menyimpan laporan TXT dan CSV.
- Menyimpan riwayat analisis.

**Menu 2 – Cari / Filter Log**

Digunakan untuk mencari data log berdasarkan:

1. Tanggal.
2. Level log.
3. Kata kunci.

**Menu 3 – Lihat Riwayat Analisis**

Digunakan untuk melihat hasil analisis yang pernah dilakukan sebelumnya.

**Menu 0 – Keluar**

Digunakan untuk mengakhiri aplikasi.

---

## 📄 Format File Log

File log menggunakan format:

```text
YYYY-MM-DD HH:MM:SS LEVEL Pesan
```

Contoh:

```text
2026-12-28 08:00:00 INFO Aplikasi dimulai
2026-12-28 08:00:05 INFO Koneksi database berhasil
2026-12-28 08:15:42 WARNING Penggunaan memori mencapai 85%
2026-12-28 08:20:10 ERROR Gagal memproses permintaan pengguna
2026-12-28 08:21:00 INFO Permintaan berhasil diproses
```

---

## 📊 Hasil Analisis

Setelah proses analisis selesai, aplikasi menghasilkan beberapa file:

| File | Keterangan |
|---|---|
| `reports/report.txt` | Laporan analisis dalam bentuk teks |
| `reports/report.csv` | Laporan analisis dalam bentuk tabel CSV |
| `reports/history.json` | Riwayat analisis sebelumnya |

Direktori `reports/` akan dibuat secara otomatis ketika hasil analisis disimpan.

---

## 👥 Tim Pengembang — JMK48

Project ini dikembangkan secara kolaboratif oleh:

| Nama | Tugas | Tanggung Jawab |
|---|---|---|
| Reza | Feature 1 | Log Reader & Parser |
| Hardi | Feature 2 | Log Analyzer & Threat Detection |
| Ijul | Feature 3 | Report & History |

---

## 🎯 Tujuan Project

Project ini dibuat untuk menerapkan pemrograman Python dalam pengolahan data log serta memahami proses pemantauan aktivitas sistem dan pendeteksian potensi ancaman keamanan.

**Python Log Analyzer — Developed by Team JMK48.**