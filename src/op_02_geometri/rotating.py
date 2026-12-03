"""
Rotasi Citra (Rotating) — Operasi Geometri.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    1. Rotasi 1/4 putaran (90 derajat CW / searah jarum jam):
       w' = h, h' = w (pertukaran lebar & tinggi)
       x' = w' - 1 - y,  y' = x
    2. Rotasi 1/2 putaran (180 derajat CW):
       x' = w' - 1 - x,  y' = h' - 1 - y
    3. Rotasi Bebas (sudut theta CCW / berlawanan arah jarum jam):
       w' = |w * cos(theta)| + |h * sin(theta)|
       h' = |w * sin(theta)| + |h * cos(theta)|
       Inverse mapping dari pusat citra tujuan -> sumber dengan nearest-neighbor.
"""

import math


def rotate_90_cw(matriks):
    """Rotasi 90 derajat searah jarum jam (CW)."""
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])

    # Ukuran baru: lebar_baru = tinggi lama, tinggi_baru = lebar lama
    lebar_baru = tinggi
    tinggi_baru = lebar
    hasil = [[0] * lebar_baru for _ in range(tinggi_baru)]

    for y in range(tinggi):
        x_baru = lebar_baru - 1 - y
        for x in range(lebar):
            y_baru = x
            hasil[y_baru][x_baru] = matriks[y][x]

    return hasil


def rotate_180_cw(matriks):
    """Rotasi 180 derajat searah jarum jam (CW)."""
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        y_baru = tinggi - 1 - y
        for x in range(lebar):
            x_baru = lebar - 1 - x
            hasil[y_baru][x_baru] = matriks[y][x]

    return hasil


def rotate_free(matriks, angle_degrees):
    """
    Rotasi bebas berlawanan arah jarum jam (CCW) sebesar angle_degrees.
    Menggunakan inverse mapping + pembulatan nearest-neighbor.
    Area di luar citra sumber diisi nilai 0 (hitam).
    """
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])

    theta = math.radians(angle_degrees)
    cos_t = math.cos(theta)
    sin_t = math.sin(theta)

    lebar_baru = max(1, int(abs(lebar * cos_t) + abs(tinggi * sin_t)))
    tinggi_baru = max(1, int(abs(lebar * sin_t) + abs(tinggi * cos_t)))
    hasil = [[0] * lebar_baru for _ in range(tinggi_baru)]

    cx_lama, cy_lama = lebar / 2.0, tinggi / 2.0
    cx_baru, cy_baru = lebar_baru / 2.0, tinggi_baru / 2.0

    for y_baru in range(tinggi_baru):
        y_rel = y_baru - cy_baru
        for x_baru in range(lebar_baru):
            x_rel = x_baru - cx_baru

            # Pemetaan balik (inverse rotation) dari tujuan -> koordinat sumber
            src_x = x_rel * cos_t + y_rel * sin_t + cx_lama
            src_y = -x_rel * sin_t + y_rel * cos_t + cy_lama

            xi = round(src_x)
            yi = round(src_y)
            if 0 <= xi < lebar and 0 <= yi < tinggi:
                hasil[y_baru][x_baru] = matriks[yi][xi]

    return hasil


def cetak_matriks(judul, matriks):
    """Mencetak matriks citra 2D secara rapi ke terminal."""
    print(f"\n{judul}:")
    for baris in matriks:
        print("  [" + ", ".join(f"{v:3d}" for v in baris) + "]")


if __name__ == "__main__":
    citra_uji = [
        [10, 20, 30],
        [40, 50, 60],
    ]

    print("=== DEMO ROTASI (ROTATING) ===")
    cetak_matriks("Citra Asli (3x2)", citra_uji)
    cetak_matriks("Rotasi 90 derajat CW (2x3)", rotate_90_cw(citra_uji))
    cetak_matriks("Rotasi 180 derajat CW (3x2)", rotate_180_cw(citra_uji))
    cetak_matriks("Rotasi Bebas 45 derajat CCW", rotate_free(citra_uji, 45))
