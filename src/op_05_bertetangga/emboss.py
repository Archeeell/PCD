"""
Efek Emboss (Timbul) — Operasi Bertetangga.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    Mask arah kiri:
        [-beta, 0, beta]
        [-beta, 1, beta]
        [-beta, 0, beta]
    Mask arah kanan atas:
        [   0, -beta, -beta]
        [beta,     1, -beta]
        [beta,  beta,     0]
    Parameter beta mengatur derajat efek timbul.
    - emboss_response() mengembalikan hasil SUM OF PRODUCTS mentah (sesuai contoh PDF).
    - emboss() menambahkan offset 128 dan mengklem ke [0, 255] untuk visualisasi.
"""

TEMPLATE_EMBOSS = {
    "Dari arah kiri": [
        [-1.0, 0.0, 1.0],
        [-1.0, 1.0, 1.0],
        [-1.0, 0.0, 1.0],
    ],
    "Dari arah kanan atas": [
        [0.0, -1.0, -1.0],
        [1.0,  1.0, -1.0],
        [1.0,  1.0,  0.0],
    ],
}


def _indeks_pantul(i, n):
    """Indeks padding pantul (reflect): -1 -> 1, n -> n - 2."""
    if n <= 1:
        return 0
    periode = 2 * (n - 1)
    i = i % periode
    if i < 0:
        i += periode
    if i >= n:
        i = periode - i
    return i


def emboss_response(matriks, beta=2, direction="Dari arah kiri"):
    """
    Menghitung respons mentah SUM OF PRODUCTS efek emboss (float) tanpa offset 128.
    """
    if not matriks or not matriks[0]:
        return []
    if direction not in TEMPLATE_EMBOSS:
        raise ValueError(f"Arah emboss tidak dikenal: {direction}")

    template = TEMPLATE_EMBOSS[direction]
    kernel = [[0.0] * 3 for _ in range(3)]
    for ky in range(3):
        for kx in range(3):
            if template[ky][kx] != 0.0:
                kernel[ky][kx] = template[ky][kx] * beta
    kernel[1][1] = 1.0

    tinggi = len(matriks)
    lebar = len(matriks[0])
    hasil = [[0.0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            total = 0.0
            for ky in range(3):
                ys = _indeks_pantul(y + ky - 1, tinggi)
                for kx in range(3):
                    xs = _indeks_pantul(x + kx - 1, lebar)
                    total += matriks[ys][xs] * kernel[ky][kx]
            hasil[y][x] = total

    return hasil


def emboss(matriks, beta=2, direction="Dari arah kiri"):
    """
    Menghitung citra efek emboss akhir (128 + respons mentah, diklem ke 0..255).
    """
    if not matriks or not matriks[0]:
        return []

    resp = emboss_response(matriks, beta, direction)
    tinggi = len(resp)
    lebar = len(resp[0])
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            v = round(128.0 + resp[y][x])
            if v < 0:
                v = 0
            elif v > 255:
                v = 255
            hasil[y][x] = v

    return hasil


def cetak_matriks(judul, matriks):
    """Mencetak matriks citra 2D secara rapi ke terminal."""
    print(f"\n{judul}:")
    for baris in matriks:
        print("  [" + ", ".join(f"{int(round(v)):4d}" for v in baris) + "]")


if __name__ == "__main__":
    data_5x5 = [
        [250, 240, 200, 200, 180],
        [240, 200, 180, 150, 150],
        [180, 160, 160, 150, 120],
        [180, 140, 120, 120, 100],
        [160, 130, 100,  80,  60],
    ]

    print("=== DEMO EFEK EMBOSS (PDF hlm. 32) ===")
    cetak_matriks("Citra Asli (5x5)", data_5x5)

    for arah in ("Dari arah kiri", "Dari arah kanan atas"):
        resp = emboss_response(data_5x5, beta=2, direction=arah)
        akhir = emboss(data_5x5, beta=2, direction=arah)
        print(f"\nEmboss {arah} (beta=2) di pusat (2,2): respons={resp[2][2]:.0f}, akhir={akhir[2][2]}")
