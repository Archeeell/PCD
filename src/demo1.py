
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

if __package__ in (None, ""):
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from src.utils import (
        IMG_DIR, PROJECT_DIR,
        load_image, simpan_pil, ke_pil, buat_kosong, get_pixel, set_pixel, salin,
    )
    from src.op_geometri import crop_image, rotate_90_cw
    from src.op_titik import convert_color
else:
    from .utils import (
        IMG_DIR, PROJECT_DIR,
        load_image, simpan_pil, ke_pil, buat_kosong, get_pixel, set_pixel, salin,
    )
    from .op_geometri import crop_image, rotate_90_cw
    from .op_titik import convert_color


def gabung_horizontal(citra_kiri, citra_kanan):
    """Gabungkan dua Citra sejajar horizontal (kiri + kanan) tanpa jarak."""
    kiri_rgb = citra_kiri if citra_kiri.mode == "RGB" else convert_color(citra_kiri)
    kanan_rgb = citra_kanan if citra_kanan.mode == "RGB" else convert_color(citra_kanan)

    tinggi = min(kiri_rgb.tinggi, kanan_rgb.tinggi)
    lebar_kiri = kiri_rgb.lebar
    lebar_kanan = kanan_rgb.lebar
    hasil = buat_kosong(lebar_kiri + lebar_kanan, tinggi, "RGB")

    for c in range(3):
        src_kiri = kiri_rgb.kanal[c]
        src_kanan = kanan_rgb.kanal[c]
        dst = hasil.kanal[c]
        for y in range(tinggi):
            dst[y][:lebar_kiri] = src_kiri[y][:lebar_kiri]
            dst[y][lebar_kiri:] = src_kanan[y][:lebar_kanan]
    return hasil


def gabung_vertikal(citra_atas, citra_bawah):
    """Gabungkan dua Citra sejajar vertikal (atas + bawah) tanpa mengubah ukuran masing-masing."""
    atas_rgb = citra_atas if citra_atas.mode == "RGB" else convert_color(citra_atas)
    bawah_rgb = citra_bawah if citra_bawah.mode == "RGB" else convert_color(citra_bawah)

    lebar = max(atas_rgb.lebar, bawah_rgb.lebar)
    tinggi_atas = atas_rgb.tinggi
    tinggi_bawah = bawah_rgb.tinggi
    offset_atas = (lebar - atas_rgb.lebar) // 2
    offset_bawah = (lebar - bawah_rgb.lebar) // 2
    hasil = buat_kosong(lebar, tinggi_atas + tinggi_bawah, "RGB")

    for c in range(3):
        src_atas = atas_rgb.kanal[c]
        src_bawah = bawah_rgb.kanal[c]
        dst = hasil.kanal[c]
        for y in range(tinggi_atas):
            dst[y][offset_atas:offset_atas + atas_rgb.lebar] = src_atas[y][:]
        for y in range(tinggi_bawah):
            dst[tinggi_atas + y][offset_bawah:offset_bawah + bawah_rgb.lebar] = src_bawah[y][:]
    return hasil


def bagi_diagonal_kuning_biru(area_kuning, warna_biru):
    """
    Membagi area kuning secara diagonal (kiri-atas ke kanan-bawah):
    - Bagian atas diagonal tetap kuning.
    - Bagian bawah diagonal diubah menjadi warna_biru (R, G, B).
    """
    hasil = salin(area_kuning)
    w, h = hasil.lebar, hasil.tinggi
    for y in range(h):
        for x in range(w):
            if y * w > x * h:
                set_pixel(hasil, x, y, warna_biru)
    return hasil


def amplop(area_kuning, warna_biru):
    """
    Membentuk pola amplop terbalik pada area_kuning:
    - Segitiga bawah (alas di bawah, puncak di tengah atas) diubah menjadi warna_biru.
    - Sisanya tetap mengikuti warna asli area_kuning.
    """
    hasil = salin(area_kuning)
    w, h = hasil.lebar, hasil.tinggi
    for y in range(h):
        for x in range(w):
            if y * w > x * h and y * w > (w - x) * h:
                set_pixel(hasil, x, y, warna_biru)
    return hasil


def main():
    input_path = os.path.join(IMG_DIR, "Test.jpg")
    output_dir = os.path.join(PROJECT_DIR, "output")
    os.makedirs(output_dir, exist_ok=True)

    # 1. Muat gambar asli (1200 x 800, RGB)
    citra_asli = load_image(input_path)
    w, h = citra_asli.lebar, citra_asli.tinggi
    mid_x = w // 2
    mid_y = h // 2  # Batas area biru atas (y: 0..400) dan kuning bawah (y: 400..800)

    print(f"Citra asli: {w}x{h} ({citra_asli.mode})")

    # 2. Bagi 2 area biru bagian atas menjadi kiri dan kanan
    biru_kiri = crop_image(citra_asli, 0, 0, mid_x, mid_y)
    biru_kanan = crop_image(citra_asli, mid_x, 0, w, mid_y)
    print(f"Area biru kiri : {biru_kiri.lebar}x{biru_kiri.tinggi} ({biru_kiri.mode})")
    print(f"Area biru kanan: {biru_kanan.lebar}x{biru_kanan.tinggi} ({biru_kanan.mode})")

    # 3. Bagian kiri: rotate 90 derajat CW
    hasil_kiri = rotate_90_cw(biru_kiri)

    # 4. Bagian kanan: rotate 90 derajat CW + grayscale
    kanan_rot90 = rotate_90_cw(biru_kanan)
    hasil_kanan = convert_color(kanan_rot90, method="luminance")

    # 5. Gabungkan (mepetkan) kedua hasil menjadi 1 gambar sejajar horizontal
    hasil_gabungan = gabung_horizontal(hasil_kiri, hasil_kanan)

    # 6. Ambil area kuning bawah (1200x400), bagi 2 diagonal (atas tetap kuning, bawah jadi biru asli)
    area_kuning = crop_image(citra_asli, 0, mid_y, w, h)
    warna_biru_asli = get_pixel(citra_asli, 0, 0)
    area_bawah_diagonal = bagi_diagonal_kuning_biru(area_kuning, warna_biru_asli)
    hasil_akhir = gabung_vertikal(hasil_gabungan, area_bawah_diagonal)
    out_akhir = os.path.join(output_dir, "hasil_akhir_gabungan.png")
    simpan_pil(hasil_akhir, out_akhir)
    print(f"Hasil akhir (+ kuning-biru diagonal): {hasil_akhir.lebar}x{hasil_akhir.tinggi} ({hasil_akhir.mode}) -> {out_akhir}")

    # 6b. Output terpisah untuk pola amplop terbalik
    area_amplop = amplop(area_kuning, warna_biru_asli)
    hasil_amplop = gabung_vertikal(hasil_gabungan, area_amplop)
    out_amplop = os.path.join(output_dir, "hasil_amplop.png")
    simpan_pil(hasil_amplop, out_amplop)
    print(f"Hasil amplop terbalik: {hasil_amplop.lebar}x{hasil_amplop.tinggi} ({hasil_amplop.mode}) -> {out_amplop}")

    # 7. Simpan ringkasan visual perbandingan (hanya Citra Asli dan Gabungan + Kuning-Biru)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].imshow(ke_pil(citra_asli))
    axes[0].set_title(f"Citra Asli ({w}x{h}, {citra_asli.mode})")
    axes[0].axis("off")

    axes[1].imshow(ke_pil(hasil_akhir))
    axes[1].set_title(f"Hasil Gabungan ({hasil_akhir.lebar}x{hasil_akhir.tinggi}, {hasil_akhir.mode})")
    axes[1].axis("off")

    plt.tight_layout()
    out_preview = os.path.join(output_dir, "perbandingan_hasil.png")
    plt.savefig(out_preview, dpi=150)
    plt.close(fig)
    print(f"Ringkasan perbandingan -> {out_preview}")


if __name__ == "__main__":
    main()
