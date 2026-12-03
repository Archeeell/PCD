"""
Thresholding Global: Metode Otsu.

Rumus:
    Pilih nilai T (0..255) yang memaksimalkan varians antar-kelas (between-class variance):
        sigma_b^2(T) = w0 * w1 * (mu0 - mu1)^2
    Keterangan:
        w0, w1   : proporsi piksel kelas background (<= T) dan foreground (> T)
        mu0, mu1 : rata-rata intensitas masing-masing kelas
"""


def otsu_threshold(matriks):
    """
    Menentukan threshold optimal menggunakan metode Otsu.
    Mengembalikan tuple (matriks_biner, T).
    Jika citra seragam (1 warna saja), mengembalikan matriks nol dan intensitas warna tsb.
    """
    if not matriks or not matriks[0]:
        return [], 0

    tinggi = len(matriks)
    lebar = len(matriks[0])
    total = tinggi * lebar

    # Langkah 1: Hitung histogram & total bobot intensitas
    hist = [0] * 256
    jumlah_total = 0
    for y in range(tinggi):
        for x in range(lebar):
            v = matriks[y][x]
            if 0 <= v <= 255:
                hist[v] += 1
                jumlah_total += v

    # Langkah 2: Uji setiap kandidat threshold T = 0..255
    terbaik = -1.0
    threshold = matriks[0][0]
    n0 = 0
    jumlah0 = 0

    for t in range(256):
        n0 += hist[t]
        jumlah0 += t * hist[t]
        n1 = total - n0
        if n0 == 0 or n1 == 0:
            continue

        mu0 = jumlah0 / n0
        mu1 = (jumlah_total - jumlah0) / n1
        w0 = n0 / total
        w1 = n1 / total
        sigma_b = w0 * w1 * (mu0 - mu1) * (mu0 - mu1)

        if sigma_b > terbaik:
            terbaik = sigma_b
            threshold = t

    # Langkah 3: Binerkan citra menggunakan T terbaik
    hasil = [[0] * lebar for _ in range(tinggi)]
    for y in range(tinggi):
        for x in range(lebar):
            hasil[y][x] = 255 if matriks[y][x] > threshold else 0

    return hasil, threshold


def cetak_matriks(judul, matriks):
    """Mencetak matriks citra 2D secara rapi ke terminal."""
    print(f"\n{judul}:")
    for baris in matriks:
        print("  [" + ", ".join(f"{v:3d}" for v in baris) + "]")


if __name__ == "__main__":
    bimodal = [
        [ 10,  10,  10,  10],
        [ 10,  10,  10,  10],
        [200, 200, 200, 200],
        [200, 200, 200, 200],
    ]

    print("=== DEMO THRESHOLDING METODE OTSU ===")
    cetak_matriks("Citra Bimodal (4x4)", bimodal)
    hasil, t = otsu_threshold(bimodal)
    cetak_matriks(f"Hasil Otsu (T = {t})", hasil)
