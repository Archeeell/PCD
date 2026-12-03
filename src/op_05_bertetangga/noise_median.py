"""
Reduksi Noise: Filter Median — Operasi Bertetangga.

Konsep materi Pengolahan Citra (Idhawati Hestiningsih):
    1. Ambil seluruh nilai piksel dalam jendela berukuran window x window.
    2. Urutkan dari nilai terkecil sampai terbesar.
    3. Ambil nilai yang berada tepat di tengah (median) sebagai nilai piksel baru.
    Efektif mereduksi noise bintik (salt-and-pepper) tanpa banyak mengaburkan tepi.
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


def median_filter(matriks, window=3):
    """Menghitung filter median lokal ukuran window x window."""
    if window < 1 or window % 2 == 0:
        raise ValueError("Ukuran jendela harus bilangan ganjil positif.")
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])
    pad = window // 2
    indeks_tengah = (window * window) // 2
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            kumpulan = []
            for wy in range(window):
                ys = _indeks_pantul(y + wy - pad, tinggi)
                for wx in range(window):
                    xs = _indeks_pantul(x + wx - pad, lebar)
                    kumpulan.append(matriks[ys][xs])

            # Urutkan nilai dalam jendela lalu ambil elemen tengah
            kumpulan.sort()
            v = round(kumpulan[indeks_tengah])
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

    print("=== DEMO FILTER MEDIAN 3x3 (PDF hlm. 31) ===")
    cetak_matriks("Citra Asli (5x5)", data_5x5)
    hasil = median_filter(data_5x5, window=3)
    cetak_matriks(f"Hasil Median 3x3 -> pusat (2,2) = {hasil[2][2]}", hasil)
