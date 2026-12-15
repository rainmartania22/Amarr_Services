from django.contrib import admin
from .models import Portfolio, PesanKontak, HargaServis, StatusServis

@admin.register(StatusServis)
class StatusServisAdmin(admin.ModelAdmin):
    list_display = ('kode_servis', 'nama_pelanggan', 'perangkat', 'status', 'estimasi_biaya', 'diperbarui')
    list_filter = ('status',)
    search_fields = ('kode_servis', 'nama_pelanggan', 'perangkat')
    list_editable = ('status',)

@admin.register(HargaServis)
class HargaServisAdmin(admin.ModelAdmin):
    list_display = ('nama_layanan', 'kategori', 'estimasi_harga', 'keterangan')
    list_filter = ('kategori',)
    search_fields = ('nama_layanan',)

admin.site.register(Portfolio)
admin.site.register(PesanKontak)