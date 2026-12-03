"""
Deteksi Gerakan (Motion Detection) — Operasi Berbasis Bingkai.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    C(x, y) = |A(x, y) - B(x, y)|
Keterangan:
    - Bagian yang tidak bergerak menghasilkan selisih = 0 (hitam).
    - Bagian yang bergerak menghasilkan nilai != 0.
"""


def detect_motion(matriks_a, matriks_b):
    """
    Menghitung selisih absolut piksel antara dua bingkai citra berurutan.
    """
    if not matriks_a or not matriks_a[0] or not matriks_b or not matriks_b[0]:
        return []

    tinggi = min(len(matriks_a), len(matriks_b))
    lebar = min(len(matriks_a[0]), len(matriks_b[0]))
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            selisih = matriks_a[y][x] - matriks_b[y][x]
            if selisih < 0:
                selisih = -selisih
            if selisih > 255:
                selisih = 255
            hasil[y][x] = selisih

    return hasil


def cetak_matriks(judul, matriks):
    """Mencetak matriks citra 2D secara rapi ke terminal."""
    print(f"\n{judul}:")
    for baris in matriks:
        print("  [" + ", ".join(f"{v:3d}" for v in baris) + "]")


if __name__ == "__main__":
    frame_a = [
        [50, 50, 200, 50],
        [50, 50, 200, 50],
        [50, 50,  50, 50],
    ]
    frame_b = [
        [50, 50,  50, 50],
        [50, 50, 200, 50],
        [50, 50, 200, 50],
    ]

    print("=== DEMO DETEKSI GERAKAN (|A - B|) ===")
    cetak_matriks("Frame A (objek di atas)", frame_a)
    cetak_matriks("Frame B (objek bergeser ke bawah)", frame_b)
    cetak_matriks("Hasil Deteksi Gerakan (0 = diam, >0 = bergerak)", detect_motion(frame_a, frame_b))
