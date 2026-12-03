"""
Reduksi Noise: Filter Gaussian — Operasi Bertetangga.

Rumus pembangkitan mask Gaussian diskret 2D:
    G(x, y) = exp( -(x^2 + y^2) / (2 * sigma^2) )
    Lalu setiap elemen kernel dibagi dengan jumlah seluruh bobot agar total = 1.
Kemudian diterapkan ke citra menggunakan korelasi SUM OF PRODUCTS + padding pantul.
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


def gaussian_kernel(size=3, sigma=1.0):
    """Membentuk mask Gaussian berukuran size x size yang ternormalisasi (total=1)."""
    if size < 1 or size % 2 == 0:
        raise ValueError("Ukuran mask harus bilangan ganjil positif.")
    if sigma <= 0:
        raise ValueError("Sigma harus lebih besar dari nol.")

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


def gaussian_filter(matriks, size=3, sigma=1.0):
    """Menerapkan filter Gaussian pada matriks grayscale 2D."""
    if not matriks or not matriks[0]:
        return []

    kernel = gaussian_kernel(size, sigma)
    tinggi = len(matriks)
    lebar = len(matriks[0])
    pad = size // 2
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            total = 0.0
            for ky in range(size):
                ys = _indeks_pantul(y + ky - pad, tinggi)
                for kx in range(size):
                    xs = _indeks_pantul(x + kx - pad, lebar)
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

    print("=== DEMO FILTER GAUSSIAN 3x3 (sigma=1.0) ===")
    kernel = gaussian_kernel(3, 1.0)
    print("\nKernel Gaussian 3x3:")
    for baris in kernel:
        print("  [" + ", ".join(f"{b:.4f}" for b in baris) + "]")

    cetak_matriks("Citra Asli (5x5)", data_5x5)
    hasil = gaussian_filter(data_5x5, size=3, sigma=1.0)
    cetak_matriks(f"Hasil Gaussian 3x3 -> pusat (2,2) = {hasil[2][2]}", hasil)
