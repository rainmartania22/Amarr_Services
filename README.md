# 🛠️ Amarr Services — IT & Device Solutions Web App

Aplikasi web profil layanan dan manajemen order servis berbasis **Django** untuk **Amarr Services** (Servis Smartphone & Laptop, Pembuatan Website, serta Instalasi Jaringan/Mikrotik).

---

## ✨ Fitur Utama

- **Pendaftaran Servis Online (Pop-up Form):** Pelanggan dapat mendaftarkan keluhan perangkat atau kebutuhan proyek langsung dari halaman utama dan otomatis mendapatkan **Kode Nota Unik** (contoh: `AMR-001`, `AMR-002`).
- **Cek Status Servis Real-Time:** Pelanggan dapat melacak progres pengerjaan, estimasi biaya, serta catatan teknisi menggunakan kode nota servis.
- **Estimasi Daftar Harga Dinamis:** Menampilkan tabel tarif layanan transparan yang dapat diperbarui sewaktu-waktu melalui panel admin.
- **Galeri Hasil Pengerjaan (Portfolio):** Dokumentasi proyek dan perbaikan perangkat lengkap dengan modal detail dan upload gambar.
- **Kontak & Integrasi Langsung WhatsApp:** Mendukung pengiriman pesan ke database sekaligus tombol *Chat Langsung via WhatsApp* tanpa harus mengisi formulir.
- **Django Admin Dashboard:** Pengelolaan status servis (dengan fitur *quick-edit* status), daftar harga, galeri portofolio, dan pesan masuk pelanggan.

---

## 🧰 Teknologi yang Digunakan

- **Backend:** Python 3, Django
- **Database:** SQLite3 (`db.sqlite3`)
- **Frontend:** HTML5, CSS3 (`custom.css`), Bootstrap 5, Font Awesome 6
- **Library Tambahan:** `Pillow` (pemrosesan upload gambar portofolio)

---

## 📁 Struktur Direktori Project

```text
AMARR-SERVICE/
├── config/             # Konfigurasi utama Django (settings.py, urls.py, wsgi.py)
├── core/               # App utama (models.py, views.py, admin.py)
├── static/             # Aset statis (CSS, JS, logo.svg, gambar template)
├── templates/          # Template HTML (index.html)
├── media/              # Folder upload gambar portofolio (dibuat otomatis)
├── manage.py           # Utilitas command-line Django
└── README.md