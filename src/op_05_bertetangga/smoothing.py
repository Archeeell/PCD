"""
Penghalusan Citra (Smoothing) — Operasi Bertetangga.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    Menghaluskan citra dengan mengalikan jendela piksel terhadap mask rerata:
    - 5 titik (plus) : [[0, 1/5, 0], [1/5, 1/5, 1/5], [0, 1/5, 0]]
    - 3x3 (9 titik)  : semua bobot = 1/9
    - 5x5 (25 titik) : semua bobot = 1/25
    Tepi citra ditangani menggunakan padding pantul (reflect).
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


def smoothing(matriks, neighborhood=3):
    """
    Menghaluskan citra grayscale menggunakan mask rerata:
    - neighborhood=5  : mask 5 titik (bentuk plus)
    - neighborhood=3  : mask 3x3 (9 titik)
    - neighborhood=25 : mask 5x5 (25 titik)
    """
    if neighborhood not in (3, 5, 25):
        raise ValueError("Pilihan neighborhood smoothing harus 3, 5, atau 25.")

    if not matriks or not matriks[0]:
        return []

    if neighborhood == 5:
        kernel = [
            [0.0, 1.0 / 5, 0.0],
            [1.0 / 5, 1.0 / 5, 1.0 / 5],
            [0.0, 1.0 / 5, 0.0],
        ]
    elif neighborhood == 25:
        w = 1.0 / 25
        kernel = [[w] * 5 for _ in range(5)]
    else:
        w = 1.0 / 9
        kernel = [[w] * 3 for _ in range(3)]

    tinggi = len(matriks)
    lebar = len(matriks[0])
    kh = len(kernel)
    kw = len(kernel[0])
    py_awal = kh // 2
    px_awal = kw // 2

    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            total = 0.0
            for ky in range(kh):
                ys = _indeks_pantul(y + ky - py_awal, tinggi)
                for kx in range(kw):
                    xs = _indeks_pantul(x + kx - px_awal, lebar)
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

    print("=== DEMO PENGHALUSAN CITRA (SMOOTHING, PDF hlm. 29-30) ===")
    cetak_matriks("Citra Asli (5x5)", data_5x5)

    for n, nama in [(5, "5 titik"), (3, "3x3 (9 titik)"), (25, "5x5 (25 titik)")]:
        h = smoothing(data_5x5, neighborhood=n)
        cetak_matriks(f"Hasil Smoothing {nama} -> pusat (2,2) = {h[2][2]}", h)
