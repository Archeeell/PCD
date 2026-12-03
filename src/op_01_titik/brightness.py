"""
Modifikasi Kecemerlangan (Brightness Modification) — Operasi Titik.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    Ko = Ki + C   (atau f'(x, y) = f(x, y) + C)
Keterangan:
    Ki : nilai keabuan piksel input (0..255)
    C  : konstanta pergeseran kecemerlangan (positif = lebih cerah, negatif = lebih gelap)
    Ko : nilai keabuan piksel output, diklem ke rentang [0, 255]
"""


def klem(nilai):
    """Batasi nilai agar tetap berada di rentang [0, 255]."""
    if nilai < 0:
        return 0
    if nilai > 255:
        return 255
    return int(nilai)


def adjust_brightness(matriks, c):
    """
    Menggeser tingkat kecemerlangan setiap piksel dengan konstanta c.

    Alur kerja:
    1. Ambil ukuran citra: tinggi (jumlah baris) dan lebar (jumlah kolom).
    2. Siapkan matriks hasil kosong berukuran sama.
    3. Telusuri setiap piksel (y, x), hitung Ki + c, lalu klem ke [0, 255].
    """
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])

    # Inisialisasi matriks hasil berukuran tinggi x lebar
    hasil = [[0] * lebar for _ in range(tinggi)]

    # Proses titik per titik: Ko = Ki + C
    for y in range(tinggi):
        for x in range(lebar):
            nilai_baru = matriks[y][x] + c
            hasil[y][x] = klem(nilai_baru)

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

    print("=== DEMO MODIFIKASI KECEMERLANGAN (BRIGHTNESS) ===")
    cetak_matriks("Citra Asli (5x5)", citra_uji)

    hasil_cerah = adjust_brightness(citra_uji, 30)
    cetak_matriks("Hasil Brightness +30 (lebih cerah, klem maks 255)", hasil_cerah)

    hasil_gelap = adjust_brightness(citra_uji, -50)
    cetak_matriks("Hasil Brightness -50 (lebih gelap, klem min 0)", hasil_gelap)
