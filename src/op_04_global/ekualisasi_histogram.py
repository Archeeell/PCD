"""
Ekualisasi Histogram (Histogram Equalization) — Operasi Global.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    1. Hitung frekuensi kemunculan tiap derajat keabuan (histogram).
    2. Hitung distribusi kumulatif Ci = sum_{j=0..i} hist[j].
    3. Hitung pemetaan nilai keabuan baru (LUT):
           Ko = floor(Ci * max_level / (w * h) + 1e-9)
    4. Ganti setiap piksel dengan nilai baru pada LUT.
"""

import math


def histogram_equalization(matriks, max_level=255):
    """
    Meratakan distribusi derajat keabuan pada matriks citra grayscale 2D.
    """
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])
    total_piksel = tinggi * lebar
    if total_piksel == 0:
        return []

    # Langkah 1: Hitung histogram
    n_bins = max_level + 1
    hist = [0] * n_bins
    for y in range(tinggi):
        for x in range(lebar):
            v = matriks[y][x]
            if 0 <= v <= max_level:
                hist[v] += 1

    # Langkah 2 & 3: Hitung distribusi kumulatif dan Look-Up Table (LUT)
    lut = [0] * n_bins
    kumulatif = 0
    for i in range(n_bins):
        kumulatif += hist[i]
        nilai_baru = int(math.floor(kumulatif * max_level / total_piksel + 1e-9))
        if nilai_baru > max_level:
            nilai_baru = max_level
        lut[i] = nilai_baru

    # Langkah 4: Petakan setiap piksel memakai LUT
    hasil = [[0] * lebar for _ in range(tinggi)]
    for y in range(tinggi):
        for x in range(lebar):
            v = matriks[y][x]
            hasil[y][x] = lut[v] if 0 <= v <= max_level else v

    return hasil


if __name__ == "__main__":
    # Contoh persis dari materi PDF hlm. 24-25 (12 piksel, derajat keabuan 0..6)
    data_pdf = [[2, 4, 3, 1, 3, 6, 4, 3, 1, 0, 3, 2]]

    print("=== DEMO EKUALISASI HISTOGRAM (PDF hlm. 24) ===")
    print("Input  :", data_pdf[0])
    hasil = histogram_equalization(data_pdf, max_level=6)
    print("Output :", hasil[0])
