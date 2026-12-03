"""
Penskalaan Citra (Scaling / Zooming) — Operasi Geometri.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    x' = Sh * x ,  y' = Sv * y
    w' = Sh * w ,  h' = Sv * h
Keterangan:
    Sh, Sv > 1 : memperbesar citra (zoom in)
    Sh, Sv < 1 : memperkecil citra (zoom out)
Pemetaan nilai piksel memakai pendekatan nearest-neighbor:
    x_sumber = min(int(x_tujuan / Sh), w - 1)
    y_sumber = min(int(y_tujuan / Sv), h - 1)
"""


def scale_image(matriks, sh, sv):
    """
    Mengubah ukuran citra dengan faktor skala horisontal sh dan vertikal sv.
    """
    if not matriks or not matriks[0]:
        raise ValueError("Matriks citra tidak boleh kosong.")
    if sh <= 0 or sv <= 0:
        raise ValueError("Faktor skala Sh dan Sv harus lebih besar dari 0.")

    tinggi = len(matriks)
    lebar = len(matriks[0])

    lebar_baru = max(1, int(round(lebar * sh)))
    tinggi_baru = max(1, int(round(tinggi * sv)))
    hasil = [[0] * lebar_baru for _ in range(tinggi_baru)]

    for y_baru in range(tinggi_baru):
        y_src = min(int(y_baru / sv), tinggi - 1)
        for x_baru in range(lebar_baru):
            x_src = min(int(x_baru / sh), lebar - 1)
            hasil[y_baru][x_baru] = matriks[y_src][x_src]

    return hasil


def cetak_matriks(judul, matriks):
    """Mencetak matriks citra 2D secara rapi ke terminal."""
    print(f"\n{judul}:")
    for baris in matriks:
        print("  [" + ", ".join(f"{v:3d}" for v in baris) + "]")


if __name__ == "__main__":
    citra_kecil = [
        [10, 20, 30],
        [40, 50, 60],
    ]

    print("=== DEMO PENSKALAAN (SCALING / ZOOMING) ===")
    cetak_matriks("Citra Asli (3x2)", citra_kecil)
    cetak_matriks("Zoom In 2x (Sh=2, Sv=2 -> 6x4)", scale_image(citra_kecil, sh=2.0, sv=2.0))
    cetak_matriks("Zoom Vertikal (Sh=1, Sv=2 -> 3x4)", scale_image(citra_kecil, sh=1.0, sv=2.0))
