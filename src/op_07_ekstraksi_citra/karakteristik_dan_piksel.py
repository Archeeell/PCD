"""
Karakteristik Citra & Akses Titik Piksel f(x, y) — Ekstraksi Citra.

Materi Pengolahan Citra (Idhawati Hestiningsih):
    - Citra digital dinyatakan sebagai matriks berukuran N (tinggi) x M (lebar).
    - Setiap elemen f(x, y) menyatakan tingkat keabuan (Grayscale 8-bit) atau
      kombinasi tiga kanal warna (R, G, B) pada True Color 24-bit.
    - Fungsi ini mendukung kedua representasi:
        * Grayscale ('L') : matriks 2D berisi int 0..255
        * RGB ('RGB')     : matriks 2D berisi tuple (R, G, B)
"""


def _deteksi_mode(matriks):
    """Deteksi otomatis apakah matriks berupa Grayscale ('L') atau RGB ('RGB')."""
    if not matriks or not matriks[0]:
        raise ValueError("Matriks citra tidak boleh kosong.")
    elemen = matriks[0][0]
    return "RGB" if isinstance(elemen, (tuple, list)) else "L"


def _klem(nilai):
    """Batasi nilai integer ke rentang [0, 255]."""
    if nilai < 0:
        return 0
    if nilai > 255:
        return 255
    return int(nilai)


def get_pixel(matriks, x, y):
    """Mengambil nilai intensitas piksel pada koordinat (x=kolom, y=baris)."""
    tinggi = len(matriks)
    lebar = len(matriks[0]) if tinggi > 0 else 0
    if not (0 <= x < lebar and 0 <= y < tinggi):
        raise IndexError(f"Koordinat ({x}, {y}) di luar batas citra ({lebar}x{tinggi}).")
    val = matriks[y][x]
    return tuple(val) if isinstance(val, (tuple, list)) else val


def set_pixel(matriks, x, y, nilai):
    """Mengatur nilai intensitas piksel pada koordinat (x=kolom, y=baris)."""
    tinggi = len(matriks)
    lebar = len(matriks[0]) if tinggi > 0 else 0
    if not (0 <= x < lebar and 0 <= y < tinggi):
        raise IndexError(f"Koordinat ({x}, {y}) di luar batas citra ({lebar}x{tinggi}).")

    mode = _deteksi_mode(matriks)
    if mode == "L":
        matriks[y][x] = _klem(nilai)
    else:
        if isinstance(nilai, (int, float)):
            v = _klem(nilai)
            matriks[y][x] = (v, v, v)
        else:
            matriks[y][x] = (_klem(nilai[0]), _klem(nilai[1]), _klem(nilai[2]))


def ekstrak_karakteristik(matriks):
    """
    Mengekstrak resolusi, total piksel, mode, jumlah channel, bit depth,
    serta nilai minimum & maksimum tiap kanal.
    """
    mode = _deteksi_mode(matriks)
    tinggi = len(matriks)
    lebar = len(matriks[0])
    total_piksel = lebar * tinggi

    if mode == "L":
        jumlah_channel = 1
        bit_depth = 8
        nilai_min, nilai_maks = 255, 0
        for y in range(tinggi):
            for x in range(lebar):
                v = matriks[y][x]
                if v < nilai_min:
                    nilai_min = v
                if v > nilai_maks:
                    nilai_maks = v
        rentang = {"Grayscale": {"min": nilai_min, "max": nilai_maks}}
    else:
        jumlah_channel = 3
        bit_depth = 24
        mins = [255, 255, 255]
        maks = [0, 0, 0]
        for y in range(tinggi):
            for x in range(lebar):
                r, g, b = matriks[y][x]
                for c, v in enumerate((r, g, b)):
                    if v < mins[c]:
                        mins[c] = v
                    if v > maks[c]:
                        maks[c] = v
        rentang = {
            "Merah (R)": {"min": mins[0], "max": maks[0]},
            "Hijau (G)": {"min": mins[1], "max": maks[1]},
            "Biru (B)":  {"min": mins[2], "max": maks[2]},
        }

    return {
        "resolusi": (lebar, tinggi),
        "lebar": lebar,
        "tinggi": tinggi,
        "total_piksel": total_piksel,
        "mode": mode,
        "jumlah_channel": jumlah_channel,
        "bit_depth": bit_depth,
        "rentang_intensitas": rentang,
    }


if __name__ == "__main__":
    citra_gray = [
        [250, 240, 200],
        [180, 160, 120],
    ]
    citra_rgb = [
        [(255, 0, 0), (0, 255, 0)],
        [(0, 0, 255), (120, 130, 140)],
    ]

    print("=== DEMO EKSTRAKSI KARAKTERISTIK & AKSES PIKSEL ===")
    for nama, c in [("Grayscale 3x2", citra_gray), ("RGB 2x2", citra_rgb)]:
        info = ekstrak_karakteristik(c)
        print(f"\n[{nama}]")
        for k, v in info.items():
            print(f"  {k:<19}: {v}")

    print(f"\nNilai awal piksel (1, 1) pada Grayscale: {get_pixel(citra_gray, 1, 1)}")
    set_pixel(citra_gray, 1, 1, 99)
    print(f"Setelah set_pixel(1, 1, 99)            : {get_pixel(citra_gray, 1, 1)}")
