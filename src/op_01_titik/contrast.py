"""
Peningkatan Kontras (Contrast Enhancement) — Operasi Titik.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    Ko = G * (Ki - P) + P
Keterangan:
    Ki : nilai keabuan piksel input (0..255)
    G  : koefisien penguatan kontras (factor > 1 meningkatkan kontras)
    P  : nilai skala keabuan pusat pengontrasan / pivot (default 128)
    Ko : nilai output, diklem ke [0, 255] lalu dipotong ke integer
"""


def adjust_contrast(matriks, factor, pivot=128):
    """
    Mengubah kontras citra menggunakan transformasi linear di sekitar titik pivot.

    Alur kerja:
    1. Ambil ukuran citra: tinggi dan lebar.
    2. Siapkan matriks hasil kosong.
    3. Untuk tiap piksel (y, x), hitung val = factor * (Ki - pivot) + pivot.
    4. Klem val ke rentang [0.0, 255.0], lalu ambil bagian bulatnya (int).
    """
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            ki = matriks[y][x]
            val = factor * (ki - pivot) + pivot

            # Klem ke rentang [0.0, 255.0] sebelum truncation ke int
            if val < 0.0:
                val = 0.0
            elif val > 255.0:
                val = 255.0

            hasil[y][x] = int(val)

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

    print("=== DEMO PENINGKATAN KONTRAS (CONTRAST) ===")
    cetak_matriks("Citra Asli (5x5)", citra_uji)

    hasil_kontras = adjust_contrast(citra_uji, factor=1.5, pivot=128)
    cetak_matriks("Hasil Kontras (G=1.5, P=128)", hasil_kontras)
