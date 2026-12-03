"""
Thresholding Lokal: Adaptive Mean Thresholding.

Rumus:
    T(x, y) = rerata_blok(x, y) - C
    Piksel output(x, y) = 255 jika f(x, y) > T(x, y), selain itu 0.
Rerata lokal dihitung dari jendela berukuran block_size x block_size (ganjil >= 3)
dengan padding pantul (reflect) pada tepi citra.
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


def adaptive_mean_threshold(matriks, block_size=11, c=2.0):
    """
    Melakukan thresholding adaptif berbasis rerata tetangga block_size x block_size.
    """
    if block_size < 3 or block_size % 2 == 0:
        raise ValueError("Ukuran blok harus bilangan ganjil >= 3.")
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])
    pad = block_size // 2
    n2 = block_size * block_size
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            jumlah = 0
            for ky in range(block_size):
                ys = _indeks_pantul(y + ky - pad, tinggi)
                for kx in range(block_size):
                    xs = _indeks_pantul(x + kx - pad, lebar)
                    jumlah += matriks[ys][xs]

            # Bandingkan f > jumlah/n2 - c <=> f * n2 > jumlah - c * n2 (hindari galat float)
            hasil[y][x] = 255 if matriks[y][x] * n2 > jumlah - c * n2 else 0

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

    print("=== DEMO ADAPTIVE MEAN THRESHOLDING (3x3, C=0) ===")
    cetak_matriks("Citra Asli (5x5)", data_5x5)
    cetak_matriks("Hasil Adaptive Mean (blok=3, C=0)", adaptive_mean_threshold(data_5x5, 3, 0))
