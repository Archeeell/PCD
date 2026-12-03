"""
Negasi Citra (Image Negation) — Operasi Titik.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    Ko = Kmax - Ki
Untuk citra grayscale 8-bit (256 derajat keabuan, Kmax = 255):
    Ko = 255 - Ki
Titik gelap (0) menjadi terang (255) dan sebaliknya.
"""


def negate(matriks):
    """
    Membalikkan nilai intensitas tiap piksel terhadap nilai maksimum 255.

    Alur kerja:
    1. Ambil ukuran citra: tinggi dan lebar.
    2. Siapkan matriks hasil kosong.
    3. Hitung Ko = 255 - Ki untuk setiap piksel (y, x).
    """
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            hasil[y][x] = 255 - matriks[y][x]

    return hasil


def cetak_matriks(judul, matriks):
    """Mencetak matriks citra 2D secara rapi ke terminal."""
    print(f"\n{judul}:")
    for baris in matriks:
        print("  [" + ", ".join(f"{v:3d}" for v in baris) + "]")


if __name__ == "__main__":
    citra_uji = [
        [250, 240, 200, 200, 180],
        [240, 200, 180, 150, 150],
        [180, 160, 160, 150, 120],
        [180, 140, 120, 120, 100],
        [160, 130, 100,  80,  60],
    ]

    print("=== DEMO NEGASI CITRA (Ko = 255 - Ki) ===")
    cetak_matriks("Citra Asli (5x5)", citra_uji)

    hasil_negasi = negate(citra_uji)
    cetak_matriks("Citra Hasil Negasi (5x5)", hasil_negasi)

    print(f"\nContoh perhitungan pada pusat (2, 2): 255 - {citra_uji[2][2]} = {hasil_negasi[2][2]}")
