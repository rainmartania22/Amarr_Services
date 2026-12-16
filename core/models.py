from django.db import models

class Portfolio(models.Model):
    judul = models.CharField(max_length=100)
    kategori = models.CharField(max_length=50, help_text="Contoh: Servis Hardware, Web Development, Jaringan")
    klien = models.CharField(max_length=100, default="Pelanggan Umum")
    gambar = models.ImageField(upload_to='portfolio/')
    deskripsi = models.TextField()
    tanggal = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.judul

class PesanKontak(models.Model):
    nama = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    whatsapp = models.CharField(max_length=20)
    pesan = models.TextField()
    dibuat_pada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama} - {self.whatsapp}"

class HargaServis(models.Model):
    KATEGORI_CHOICES = [
        ('Servis Perangkat', 'Servis Perangkat'),
        ('Pembuatan Website', 'Pembuatan Website'),
        ('Instalasi Jaringan', 'Instalasi Jaringan'),
    ]
    kategori = models.CharField(max_length=50, choices=KATEGORI_CHOICES, default='Servis Perangkat')
    nama_layanan = models.CharField(max_length=100, help_text="Contoh: Instal Ulang Windows + Aplikasi")
    estimasi_harga = models.CharField(max_length=50, help_text="Contoh: Rp 50.000 - Rp 100.000")
    keterangan = models.CharField(max_length=150, blank=True, help_text="Contoh: Pengerjaan 1-2 jam, garansi 7 hari")

    def __str__(self):
        return f"{self.nama_layanan} ({self.estimasi_harga})"

class StatusServis(models.Model):
    STATUS_CHOICES = [
        ('Diterima', 'Diterima / Masuk Antrean'),
        ('Pengecekan', 'Sedang Dicek Teknisi'),
        ('Pengerjaan', 'Sedang Dikerjakan'),
        ('Menunggu Sparepart', 'Menunggu Sparepart'),
        ('Selesai', 'Selesai - Siap Diambil'),
        ('Diambil', 'Sudah Diambil Pelanggan'),
    ]
    kode_servis = models.CharField(max_length=20, unique=True, help_text="Contoh: AMR-001")
    nama_pelanggan = models.CharField(max_length=100)
    whatsapp = models.CharField(max_length=20, default="", blank=True, help_text="Contoh: 08123456789")
    perangkat = models.CharField(max_length=100, help_text="Contoh: Laptop Asus VivoBook / Router Mikrotik")
    keluhan = models.TextField()
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='Diterima')
    estimasi_biaya = models.CharField(max_length=50, default="Menunggu pengecekan")
    catatan_teknisi = models.TextField(blank=True, help_text="Info progres untuk dilihat pelanggan")
    diperbarui = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.kode_servis} - {self.nama_pelanggan} ({self.status})"

class Testimoni(models.Model):
    nama_pelanggan = models.CharField(max_length=100)
    layanan = models.CharField(max_length=100, help_text="Contoh: Servis Laptop / Pembuatan Website")
    ulasan = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5, choices=[(i, f"{i} Bintang") for i in range(1, 6)])
    tanggal = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama_pelanggan} ({self.rating}★)"