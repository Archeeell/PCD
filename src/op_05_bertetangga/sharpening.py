"""
Penajaman Citra (Sharpening) — Operasi Bertetangga.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    Menjumlahkan citra asli dengan komponen tepinya yang dikendalikan parameter alpha:
    - Mask 5 titik:
        [  0   , -alpha    ,  0    ]
        [-alpha, 1+4*alpha , -alpha]
        [  0   , -alpha    ,  0    ]
    - Mask 9 titik:
        [-alpha, -alpha    , -alpha]
        [-alpha, 1+8*alpha , -alpha]
        [-alpha, -alpha    , -alpha]
"""


def _indeks_pantul(i, n):
    """Indeks padding pantul (reflect): -1 -> 1, n -> n - 2."""
    if n <= 1:
        return 0
    periode = 2 * (n - 1)
    i = i % periode
    if i < 0:
        i += periode
    if i >= n:
        i = periode - i
    return i


def sharpening(matriks, alpha=1.0, neighborhood=5):
    """
    Menajamkan tepi objek pada citra menggunakan mask 5 titik atau 9 titik.
    """
    if neighborhood not in (5, 9):
        raise ValueError("Pilihan neighborhood sharpening harus 5 atau 9.")

    if not matriks or not matriks[0]:
        return []

    a = float(alpha)
    if neighborhood == 5:
        kernel = [
            [0.0, -a, 0.0],
            [-a, 1.0 + 4.0 * a, -a],
            [0.0, -a, 0.0],
        ]
    else:
        kernel = [
            [-a, -a, -a],
            [-a, 1.0 + 8.0 * a, -a],
            [-a, -a, -a],
        ]

    tinggi = len(matriks)
    lebar = len(matriks[0])
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            total = 0.0
            for ky in range(3):
                ys = _indeks_pantul(y + ky - 1, tinggi)
                for kx in range(3):
                    xs = _indeks_pantul(x + kx - 1, lebar)
                    total += matriks[ys][xs] * kernel[ky][kx]

            v = round(total)
            if v < 0:
                v = 0
            elif v > 255:
                v = 255
            hasil[y][x] = v

    return hasil


def cetak_matriks(judul, matriks):
    """Mencetak matriks citra 2D secara rapi ke terminal."""
    print(f"\n{judul}:")
    for baris in matriks:
        print("  [" + ", ".join(f"{v:3d}" for v in baris) + "]")


if __name__ == "__main__":
    data_5x5 = [
        [250, 240, 200, 200, 180],
        [240, 200, 180, 150, 150],
        [180, 160, 160, 150, 120],
        [180, 140, 120, 120, 100],
        [160, 130, 100,  80,  60],
    ]

    print("=== DEMO PENAJAMAN CITRA (SHARPENING, PDF hlm. 30) ===")
    cetak_matriks("Citra Asli (5x5)", data_5x5)

    h5 = sharpening(data_5x5, alpha=1.0, neighborhood=5)
    cetak_matriks(f"Sharpening 5 titik alpha=1 -> pusat (2,2) = {h5[2][2]}", h5)

    h9 = sharpening(data_5x5, alpha=1.0, neighborhood=9)
    cetak_matriks(f"Sharpening 9 titik alpha=1 -> pusat (2,2) = {h9[2][2]}", h9)
