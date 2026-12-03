"""
Penggabungan Citra (Image Blending) — Operasi Berbasis Bingkai.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    C(x, y) = wa * A(x, y) + wb * B(x, y)
dengan wa + wb = 1 (bobot masing-masing citra).
Jika ukuran A dan B berbeda, area operasi diambil dari irisan (min tinggi, min lebar).
"""


def blend_images(matriks_a, matriks_b, wa, wb):
    """
    Menggabungkan dua matriks citra dengan bobot wa dan wb.
    Hasil diklem ke [0.0, 255.0] lalu dipotong ke integer.
    """
    if not matriks_a or not matriks_a[0] or not matriks_b or not matriks_b[0]:
        return []

    tinggi = min(len(matriks_a), len(matriks_b))
    lebar = min(len(matriks_a[0]), len(matriks_b[0]))
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            val = wa * matriks_a[y][x] + wb * matriks_b[y][x]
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
    citra_a = [
        [200, 180, 160],
        [140, 120, 100],
    ]
    citra_b = [
        [100, 100, 100],
        [ 40, 220, 200],
    ]

    print("=== DEMO IMAGE BLENDING (wa=0.4, wb=0.6) ===")
    cetak_matriks("Citra A", citra_a)
    cetak_matriks("Citra B", citra_b)
    cetak_matriks("Hasil Blending", blend_images(citra_a, citra_b, wa=0.4, wb=0.6))
