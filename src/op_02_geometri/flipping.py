"""
Pencerminan Citra (Flipping) — Operasi Geometri.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    1. Pencerminan Horisontal (sumbu Y) : x' = w - 1 - x , y' = y
    2. Pencerminan Vertikal   (sumbu X) : x' = x         , y' = h - 1 - y
    3. Pencerminan Kombinasi  (X dan Y) : x' = w - 1 - x , y' = h - 1 - y
Keterangan: w = lebar citra (kolom), h = tinggi citra (baris).
"""


def flip_horizontal(matriks):
    """Pencerminan horisontal (kiri <-> kanan): x' = w - 1 - x."""
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            x_baru = lebar - 1 - x
            hasil[y][x_baru] = matriks[y][x]

    return hasil


def flip_vertical(matriks):
    """Pencerminan vertikal (atas <-> bawah): y' = h - 1 - y."""
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        y_baru = tinggi - 1 - y
        for x in range(lebar):
            hasil[y_baru][x] = matriks[y][x]

    return hasil


def flip_combined(matriks):
    """Pencerminan kombinasi (horisontal + vertikal): x' = w - 1 - x, y' = h - 1 - y."""
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        y_baru = tinggi - 1 - y
        for x in range(lebar):
            x_baru = lebar - 1 - x
            hasil[y_baru][x_baru] = matriks[y][x]

    return hasil


def cetak_matriks(judul, matriks):
    """Mencetak matriks citra 2D secara rapi ke terminal."""
    print(f"\n{judul}:")
    for baris in matriks:
        print("  [" + ", ".join(f"{v:3d}" for v in baris) + "]")


if __name__ == "__main__":
    citra_uji = [
        [10, 20, 30],
        [40, 50, 60],
    ]

    print("=== DEMO PENCERMINAN (FLIPPING) ===")
    cetak_matriks("Citra Asli (3x2)", citra_uji)
    cetak_matriks("Flip Horisontal (x' = w - 1 - x)", flip_horizontal(citra_uji))
    cetak_matriks("Flip Vertikal (y' = h - 1 - y)", flip_vertical(citra_uji))
    cetak_matriks("Flip Kombinasi", flip_combined(citra_uji))
