from urllib.parse import quote
from django.contrib import admin
from django.utils.html import format_html
from .models import Portfolio, PesanKontak, HargaServis, StatusServis, Testimoni

# Kustomisasi Judul Panel Admin
admin.site.site_header = "Amarr Services Control Panel"
admin.site.site_title = "Admin Amarr Services"
admin.site.index_title = "Manajemen Operasional & Layanan"

@admin.register(StatusServis)
class StatusServisAdmin(admin.ModelAdmin):
    list_display = ('kode_servis', 'nama_pelanggan', 'perangkat', 'status', 'estimasi_biaya', 'kabari_wa', 'diperbarui')
    list_filter = ('status',)
    search_fields = ('kode_servis', 'nama_pelanggan', 'whatsapp', 'perangkat')
    list_editable = ('status', 'estimasi_biaya')

    @admin.display(description="Aksi WhatsApp")
    def kabari_wa(self, obj):
        if not obj.whatsapp:
            return "-"
        # Normalisasi nomor HP (08xxx -> 628xxx)
        nomor = ''.join(filter(str.isdigit, obj.whatsapp))
        if nomor.startswith('0'):
            nomor = '6283865177778'[1:]

        pesan = (
            f"Halo Kak *{obj.nama_pelanggan}*, update dari *Amarr Services*:\n\n"
            f"• Kode Nota: *{obj.kode_servis}*\n"
            f"• Perangkat/Layanan: {obj.perangkat}\n"
            f"• Status Terkini: *{obj.status}*\n"
            f"• Estimasi Biaya: *{obj.estimasi_biaya}*\n"
        )
        if obj.catatan_teknisi:
            pesan += f"• Catatan: {obj.catatan_teknisi}\n"
        pesan += "\nTerima kasih telah mempercayakan layanan Anda kepada kami."

        url = f"https://wa.me/{nomor}?text={quote(pesan)}"
        return format_html(
            '<a href="{}" target="_blank" style="background:#25D366; color:#fff; padding:4px 10px; border-radius:4px; text-decoration:none; font-weight:bold; font-size:12px; white-space:nowrap;">Kabari WA</a>',
            url
        )

@admin.register(HargaServis)
class HargaServisAdmin(admin.ModelAdmin):
    list_display = ('nama_layanan', 'kategori', 'estimasi_harga', 'keterangan')
    list_filter = ('kategori',)
    search_fields = ('nama_layanan',)

@admin.register(Testimoni)
class TestimoniAdmin(admin.ModelAdmin):
    list_display = ('nama_pelanggan', 'layanan', 'rating', 'tanggal')
    list_filter = ('rating',)

admin.site.register(Portfolio)
admin.site.register(PesanKontak)