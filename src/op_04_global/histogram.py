"""
Histogram Tingkat Keabuan (Gray-Level Histogram) — Operasi Global.

Konsep materi Pengolahan Citra (Idhawati Hestiningsih):
    Histogram menunjukkan jumlah piksel (frekuensi kemunculan) untuk setiap
    derajat keabuan 0 .. max_level di seluruh citra.
"""


def hitung_histogram(matriks, max_level=255):
    """
    Menghitung frekuensi kemunculan tiap derajat keabuan pada matriks 2D.
    Mengembalikan list sepanjang max_level + 1.
    """
    hist = [0] * (max_level + 1)
    if not matriks or not matriks[0]:
        return hist

    tinggi = len(matriks)
    lebar = len(matriks[0])

    for y in range(tinggi):
        for x in range(lebar):
            nilai = matriks[y][x]
            if 0 <= nilai <= max_level:
                hist[nilai] += 1

    return hist


def cetak_histogram(hist):
    """Mencetak histogram sederhana dalam bentuk tabel & batang ASCII."""
    print("\nLevel | Frekuensi | Grafik")
    print("-" * 36)
    for level, jumlah in enumerate(hist):
        if jumlah > 0:
            batang = "#" * min(jumlah, 30)
            print(f" {level:3d}  | {jumlah:9d} | {batang}")


if __name__ == "__main__":
    data_pdf = [
        [2, 4, 3, 1, 3, 6, 4, 3, 1, 0, 3, 2],
    ]

    print("=== DEMO HISTOGRAM TINGKAT KEABUAN ===")
    print("Data piksel:", data_pdf[0])
    hist = hitung_histogram(data_pdf, max_level=6)
    cetak_histogram(hist)
