from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Portfolio, PesanKontak, HargaServis, StatusServis

def home(request):
    if request.method == 'POST':
        form_type = request.POST.get('form_type')

        # 1. Jika yang dikirim adalah Form Daftar Servis (dari Pop-up Modal)
        if form_type == 'daftar_servis':
            nama = request.POST.get('nama_pelanggan')
            whatsapp = request.POST.get('whatsapp')
            layanan = request.POST.get('jenis_layanan')
            perangkat = request.POST.get('perangkat')
            metode = request.POST.get('metode')
            keluhan = request.POST.get('keluhan')

            if nama and whatsapp and perangkat and keluhan:
                # Generate kode otomatis: AMR-001, AMR-002, dst.
                last_servis = StatusServis.objects.order_by('-id').first()
                next_id = (last_servis.id + 1) if last_servis else 1
                kode_baru = f"AMR-{next_id:03d}"

                # Pastikan kode unik jika sebelumnya ada yang dihapus
                while StatusServis.objects.filter(kode_servis=kode_baru).exists():
                    next_id += 1
                    kode_baru = f"AMR-{next_id:03d}"

                StatusServis.objects.create(
                    kode_servis=kode_baru,
                    nama_pelanggan=nama,
                    perangkat=f"[{layanan}] {perangkat}",
                    keluhan=keluhan,
                    status='Diterima',
                    catatan_teknisi=f"No. WA: {whatsapp} | Metode: {metode}"
                )

                messages.success(
                    request,
                    f"Pendaftaran servis berhasil! Kode Nota Anda adalah {kode_baru}. Simpan kode ini untuk mengecek progres servis Anda."
                )
                return redirect(f"/?kode={kode_baru}#cek-status")

        # 2. Jika yang dikirim adalah Form Kontak Biasa di bagian bawah
        else:
            nama = request.POST.get('nama')
            email = request.POST.get('email')
            whatsapp = request.POST.get('whatsapp')
            pesan = request.POST.get('pesan')

            if nama and whatsapp and pesan:
                PesanKontak.objects.create(
                    nama=nama,
                    email=email,
                    whatsapp=whatsapp,
                    pesan=pesan
                )
                messages.success(request, 'Pesan berhasil dikirim! Kami akan segera menghubungi Anda.')
                return redirect('/#contact')

    # Pencarian Status Servis berdasarkan kode nota
    kode_dicari = request.GET.get('kode', '').strip().upper()
    hasil_servis = None
    tidak_ditemukan = False

    if kode_dicari:
        hasil_servis = StatusServis.objects.filter(kode_servis__iexact=kode_dicari).first()
        if not hasil_servis:
            tidak_ditemukan = True

    portfolios = Portfolio.objects.all().order_by('-id')
    daftar_harga = HargaServis.objects.all().order_by('kategori', 'id')

    context = {
        'portfolios': portfolios,
        'daftar_harga': daftar_harga,
        'hasil_servis': hasil_servis,
        'kode_dicari': kode_dicari,
        'tidak_ditemukan': tidak_ditemukan,
    }
    return render(request, 'index.html', context)