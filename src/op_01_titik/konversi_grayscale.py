"""
Konversi Citra True Color (RGB) <-> Grayscale — Operasi Titik.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    1. Rerata sederhana : Ko = (R + G + B) / 3
    2. Bobot NTSC       : Ko = 0.299 * R + 0.587 * G + 0.114 * B
       (Mata manusia paling sensitif terhadap hijau, lalu merah, terakhir biru.)

Konversi balik Grayscale -> RGB:
    Setiap piksel abu-abu v diduplikasi ke ketiga kanal menjadi (v, v, v).
"""


def rgb_ke_grayscale(citra_rgb):
    """
    Mengonversi citra RGB (list 2D tuple (R, G, B)) menjadi matriks grayscale 2D (0..255)
    menggunakan bobot luminance NTSC: 0.299*R + 0.587*G + 0.114*B.
    """
    if not citra_rgb or not citra_rgb[0]:
        return []

    tinggi = len(citra_rgb)
    lebar = len(citra_rgb[0])
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            r, g, b = citra_rgb[y][x]
            val = 0.299 * r + 0.587 * g + 0.114 * b

            # Klem ke [0.0, 255.0] lalu potong ke integer
            if val < 0.0:
                val = 0.0
            elif val > 255.0:
                val = 255.0

            hasil[y][x] = int(val)

    return hasil


def grayscale_ke_rgb(matriks):
    """
    Mengonversi matriks grayscale 2D menjadi matriks RGB 2D
    dengan menduplikasi nilai intensitas ke (v, v, v).
    """
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])
    hasil = [[(0, 0, 0)] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            v = matriks[y][x]
            hasil[y][x] = (v, v, v)

    return hasil


if __name__ == "__main__":
    citra_rgb_uji = [
        [(255, 0, 0),   (0, 255, 0),   (0, 0, 255)],
        [(255, 255, 0), (150, 0, 150), (100, 150, 200)],
    ]

    print("=== DEMO KONVERSI RGB <-> GRAYSCALE ===")
    print("\nCitra RGB Input:")
    for baris in citra_rgb_uji:
        print(" ", baris)

    hasil_gray = rgb_ke_grayscale(citra_rgb_uji)
    print("\nHasil Grayscale (0.299R + 0.587G + 0.114B):")
    for baris in hasil_gray:
        print("  [" + ", ".join(f"{v:3d}" for v in baris) + "]")

    hasil_rgb_balik = grayscale_ke_rgb(hasil_gray)
    print("\nKonversi Balik Grayscale -> RGB:")
    for baris in hasil_rgb_balik:
        print(" ", baris)
