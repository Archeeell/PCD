"""
Thresholding Lokal: Adaptive Gaussian Thresholding.

Rumus:
    T(x, y) = rerata_berbobot_gaussian(x, y) - C
    sigma = 0.3 * ((block_size - 1) * 0.5 - 1) + 0.8
    Bobot kernel G(dx, dy) = exp(-(dx^2 + dy^2) / (2 * sigma^2)), dinormalisasi total=1.
    Piksel output(x, y) = 255 jika f(x, y) > T(x, y), selain itu 0.
"""

import math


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


def _buat_kernel_gaussian(size, sigma):
    """Membentuk mask Gaussian size x size ternormalisasi."""
    half = size // 2
    kernel = [[0.0] * size for _ in range(size)]
    total = 0.0
    for ky in range(size):
        dy = ky - half
        for kx in range(size):
            dx = kx - half
            bobot = math.exp(-(dx * dx + dy * dy) / (2.0 * sigma * sigma))
            kernel[ky][kx] = bobot
            total += bobot

    for ky in range(size):
        for kx in range(size):
            kernel[ky][kx] /= total
    return kernel


def adaptive_gaussian_threshold(matriks, block_size=11, c=2.0):
    """
    Melakukan thresholding adaptif berbasis rerata berbobot Gaussian lokal.
    """
    if block_size < 3 or block_size % 2 == 0:
        raise ValueError("Ukuran blok harus bilangan ganjil >= 3.")
    if not matriks or not matriks[0]:
        return []

    sigma = 0.3 * ((block_size - 1) * 0.5 - 1) + 0.8
    kernel = _buat_kernel_gaussian(block_size, sigma)

    tinggi = len(matriks)
    lebar = len(matriks[0])
    pad = block_size // 2
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            rerata_gauss = 0.0
            for ky in range(block_size):
                ys = _indeks_pantul(y + ky - pad, tinggi)
                for kx in range(block_size):
                    xs = _indeks_pantul(x + kx - pad, lebar)
                    rerata_gauss += matriks[ys][xs] * kernel[ky][kx]

            hasil[y][x] = 255 if matriks[y][x] > rerata_gauss - c else 0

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

    print("=== DEMO ADAPTIVE GAUSSIAN THRESHOLDING (3x3, C=0) ===")
    cetak_matriks("Citra Asli (5x5)", data_5x5)
    cetak_matriks("Hasil Adaptive Gaussian (blok=3, C=0)", adaptive_gaussian_threshold(data_5x5, 3, 0))
