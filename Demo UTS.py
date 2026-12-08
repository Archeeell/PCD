import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJECT_DIR, "img")


# ===========================================================================
# Struktur Data Citra & Fungsi Bantu (dari utils.py)
# ===========================================================================

class Citra:
    """
    Representasi citra sebagai daftar kanal 2D.
      lebar  (int) : lebar citra (jumlah kolom)
      tinggi (int) : tinggi citra (jumlah baris)
      mode   (str) : "L" untuk grayscale, "RGB" untuk warna
      kanal  (list): list[kanal_idx][baris][kolom] = nilai int 0-255
    """
    __slots__ = ("lebar", "tinggi", "mode", "kanal")

    def __init__(self, lebar, tinggi, mode, kanal):
        self.lebar = lebar
        self.tinggi = tinggi
        self.mode = mode
        self.kanal = kanal


def buat_kosong(lebar, tinggi, mode, nilai=0):
    """Buat Citra kosong; semua piksel diisi dengan nilai (default 0)."""
    n = 1 if mode == "L" else 3
    kanal = [[[nilai] * lebar for _ in range(tinggi)] for _ in range(n)]
    return Citra(lebar, tinggi, mode, kanal)


def salin(citra):
    """Buat salinan dalam (deep copy) dari sebuah Citra."""
    kanal_baru = []
    for c in range(len(citra.kanal)):
        kanal_baru.append([list(baris) for baris in citra.kanal[c]])
    return Citra(citra.lebar, citra.tinggi, citra.mode, kanal_baru)


def klem(nilai):
    """Batasi nilai integer ke rentang [0, 255]."""
    if nilai < 0:
        return 0
    if nilai > 255:
        return 255
    return nilai


def get_pixel(citra, x, y):
    """Mengambil nilai intensitas titik piksel pada koordinat (x, y)."""
    if not (0 <= x < citra.lebar and 0 <= y < citra.tinggi):
        raise IndexError(f"Koordinat ({x}, {y}) di luar batas citra ({citra.lebar}x{citra.tinggi})")
    if citra.mode == "L":
        return citra.kanal[0][y][x]
    return (citra.kanal[0][y][x], citra.kanal[1][y][x], citra.kanal[2][y][x])


def set_pixel(citra, x, y, nilai):
    """Mengatur nilai intensitas titik piksel pada koordinat (x, y)."""
    if not (0 <= x < citra.lebar and 0 <= y < citra.tinggi):
        raise IndexError(f"Koordinat ({x}, {y}) di luar batas citra ({citra.lebar}x{citra.tinggi})")
    if citra.mode == "L":
        citra.kanal[0][y][x] = klem(int(nilai))
    else:
        if isinstance(nilai, (int, float)):
            v = klem(int(nilai))
            citra.kanal[0][y][x] = v
            citra.kanal[1][y][x] = v
            citra.kanal[2][y][x] = v
        else:
            citra.kanal[0][y][x] = klem(int(nilai[0]))
            citra.kanal[1][y][x] = klem(int(nilai[1]))
            citra.kanal[2][y][x] = klem(int(nilai[2]))


def ke_pil(citra):
    """Konversi Citra ke objek PIL.Image."""
    img = Image.new(citra.mode, (citra.lebar, citra.tinggi))
    if citra.mode == "L":
        for y in range(citra.tinggi):
            row = citra.kanal[0][y]
            for x in range(citra.lebar):
                img.putpixel((x, y), row[x])
    else:
        r_k, g_k, b_k = citra.kanal[0], citra.kanal[1], citra.kanal[2]
        for y in range(citra.tinggi):
            r_row, g_row, b_row = r_k[y], g_k[y], b_k[y]
            for x in range(citra.lebar):
                img.putpixel((x, y), (r_row[x], g_row[x], b_row[x]))
    return img


def dari_pil(gambar):
    """Konversi PIL.Image ke Citra."""
    lebar, tinggi = gambar.size
    mode = gambar.mode

    if mode == "L":
        kanal = [[[0] * lebar for _ in range(tinggi)]]
        for y in range(tinggi):
            row = kanal[0][y]
            for x in range(lebar):
                row[x] = gambar.getpixel((x, y))
    else:
        kanal = [[[0] * lebar for _ in range(tinggi)] for _ in range(3)]
        r_k, g_k, b_k = kanal[0], kanal[1], kanal[2]
        for y in range(tinggi):
            r_row, g_row, b_row = r_k[y], g_k[y], b_k[y]
            for x in range(lebar):
                p = gambar.getpixel((x, y))
                r_row[x] = p[0]
                g_row[x] = p[1]
                b_row[x] = p[2]

    return Citra(lebar, tinggi, mode, kanal)


def load_image(filepath, mode=None):
    """Memuat gambar dari path dan mengembalikannya sebagai Citra."""
    img = Image.open(filepath)
    if mode is not None:
        if img.mode != mode:
            img = img.convert(mode)
    elif img.mode not in ("L", "RGB"):
        img = img.convert("RGB")
    return dari_pil(img)


def simpan_pil(citra, path):
    """Simpan Citra ke file via PIL."""
    ke_pil(citra).save(path)


# ===========================================================================
# Operasi Geometri & Titik (dari op_geometri.py & op_titik.py)
# ===========================================================================

def rotate_90_cw(citra):
    """Rotasi 90 derajat searah jarum jam."""
    lebar_baru = citra.tinggi
    tinggi_baru = citra.lebar
    hasil = buat_kosong(lebar_baru, tinggi_baru, citra.mode)
    h_src = citra.tinggi
    for c in range(len(citra.kanal)):
        k_src = citra.kanal[c]
        k_dst = hasil.kanal[c]
        for y_src in range(citra.tinggi):
            src_row = k_src[y_src]
            x_dst = h_src - 1 - y_src
            for x_src in range(citra.lebar):
                y_dst = x_src
                k_dst[y_dst][x_dst] = src_row[x_src]
    return hasil


def crop_image(citra, xl, yt, xr, yb):
    """Memotong area [xl:xr) x [yt:yb)."""
    new_w = xr - xl
    new_h = yb - yt
    hasil = buat_kosong(new_w, new_h, citra.mode)
    for c in range(len(citra.kanal)):
        k_src = citra.kanal[c]
        k_dst = hasil.kanal[c]
        for y in range(new_h):
            src_row = k_src[yt + y]
            dst_row = k_dst[y]
            for x in range(new_w):
                dst_row[x] = src_row[xl + x]
    return hasil


def convert_color(citra, method="luminance"):
    """Konversi RGB <-> Grayscale."""
    if citra.mode == "RGB":
        metode = method.strip().lower()
        use_average = metode in ("average", "mean", "rata-rata", "rata_rata")
        if not use_average and metode not in ("luminance", "ntsc"):
            raise ValueError(f"Metode konversi grayscale tidak dikenal: {method}")

        hasil = buat_kosong(citra.lebar, citra.tinggi, "L")
        k_dst = hasil.kanal[0]
        r_k, g_k, b_k = citra.kanal[0], citra.kanal[1], citra.kanal[2]
        for y in range(citra.tinggi):
            r_row, g_row, b_row = r_k[y], g_k[y], b_k[y]
            dst_row = k_dst[y]
            if use_average:
                for x in range(citra.lebar):
                    dst_row[x] = int((r_row[x] + g_row[x] + b_row[x]) / 3.0)
            else:
                for x in range(citra.lebar):
                    val = 0.299 * r_row[x] + 0.587 * g_row[x] + 0.114 * b_row[x]
                    if val < 0.0:
                        val = 0.0
                    elif val > 255.0:
                        val = 255.0
                    dst_row[x] = int(val)
        return hasil
    else:
        hasil = buat_kosong(citra.lebar, citra.tinggi, "RGB")
        k_src = citra.kanal[0]
        for y in range(citra.tinggi):
            src_row = k_src[y]
            for c in range(3):
                dst_row = hasil.kanal[c][y]
                for x in range(citra.lebar):
                    dst_row[x] = src_row[x]
        return hasil


# ===========================================================================
# Fungsi Gabung & Pola (dari demo1.py)
# ===========================================================================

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
    - Segitiga bawah (alas di bawah, puncak di tengah) diubah menjadi warna_biru.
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
    mid_y = h // 2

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

    # 7. Simpan ringkasan visual perbandingan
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
