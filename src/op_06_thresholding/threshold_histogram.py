"""
Thresholding Global: Histogram Analysis (CDF Ternormalisasi).

Alur kerja:
    1. Hitung histogram tingkat keabuan citra grayscale (0..255).
    2. Hitung distribusi kumulatif (CDF) dan normalisasikan dengan total piksel.
    3. Pilih ambang T sebagai nilai intensitas pertama saat CDF / total > 0.5.
    4. Binerkan citra: piksel > T -> 255 (putih), selain itu -> 0 (hitam).
"""


def histogram_analysis_threshold(matriks):
    """
    Menentukan threshold global dari titik median CDF ternormalisasi (> 0.5).
    Mengembalikan tuple (matriks_biner, T).
    """
    if not matriks or not matriks[0]:
        return [], 0

    tinggi = len(matriks)
    lebar = len(matriks[0])
    total = tinggi * lebar

    # Langkah 1: Hitung histogram 256 bin
    hist = [0] * 256
    for y in range(tinggi):
        for x in range(lebar):
            v = matriks[y][x]
            if 0 <= v <= 255:
                hist[v] += 1

    # Langkah 2 & 3: Cari T saat CDF ternormalisasi > 0.5
    threshold = 255
    kumulatif = 0
    for i in range(256):
        kumulatif += hist[i]
        if kumulatif / total > 0.5:
            threshold = i
            break

    # Langkah 4: Binerkan citra
    hasil = [[0] * lebar for _ in range(tinggi)]
    for y in range(tinggi):
        for x in range(lebar):
            hasil[y][x] = 255 if matriks[y][x] > threshold else 0

    return hasil, threshold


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

    print("=== DEMO THRESHOLDING HISTOGRAM ANALYSIS (CDF > 0.5) ===")
    cetak_matriks("Citra Asli (5x5)", data_5x5)
    hasil, t = histogram_analysis_threshold(data_5x5)
    cetak_matriks(f"Hasil Thresholding (T = {t})", hasil)
