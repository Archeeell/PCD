"""
Pemotongan Citra (Cropping) — Operasi Geometri.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    x' = x - xL   untuk x = xL sampai xR - 1
    y' = y - yT   untuk y = yT sampai yB - 1
Ukuran hasil:
    w' = xR - xL,  h' = yB - yT
Keterangan: (xL, yT) pojok kiri atas, (xR, yB) pojok kanan bawah (eksklusif).
"""


def crop_image(matriks, xl, yt, xr, yb):
    """
    Memotong sebagian area citra pada rentang kolom [xl, xr) dan baris [yt, yb).
    """
    if not matriks or not matriks[0]:
        raise ValueError("Matriks citra tidak boleh kosong.")

    tinggi = len(matriks)
    lebar = len(matriks[0])

    if not (0 <= xl < xr <= lebar) or not (0 <= yt < yb <= tinggi):
        raise ValueError(
            f"Batas crop ({xl}, {yt})-({xr}, {yb}) tidak valid untuk ukuran {lebar}x{tinggi}."
        )

    lebar_baru = xr - xl
    tinggi_baru = yb - yt
    hasil = [[0] * lebar_baru for _ in range(tinggi_baru)]

    for y_baru in range(tinggi_baru):
        y_lama = yt + y_baru
        for x_baru in range(lebar_baru):
            x_lama = xl + x_baru
            hasil[y_baru][x_baru] = matriks[y_lama][x_lama]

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

    print("=== DEMO PEMOTONGAN (CROPPING) ===")
    cetak_matriks("Citra Asli (5x5)", citra_uji)

    hasil_crop = crop_image(citra_uji, xl=1, yt=1, xr=4, yb=4)
    cetak_matriks("Hasil Crop area x=[1..3], y=[1..3] (3x3)", hasil_crop)
