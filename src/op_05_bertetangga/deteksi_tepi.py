"""
Deteksi Tepi (Edge Detection) — Operasi Bertetangga.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    Korelasi SUM OF PRODUCTS (kernel TIDAK dibalik) dengan padding pantul (reflect):
        h(x, y) = sum_u sum_v kernel(u, v) * f(x + u, y + v)

    Operator Gradien (2 mask K1 & K2):
    - Roberts   (2x2) : [[1, 0], [0, -1]] dan [[0, 1], [-1, 0]]
    - Prewitt   (3x3) : [[-1,0,1],[-1,0,1],[-1,0,1]] dan [[-1,-1,-1],[0,0,0],[1,1,1]]
    - Sobel     (3x3) : [[-1,0,1],[-2,0,2],[-1,0,1]] dan [[-1,-2,-1],[0,0,0],[1,2,1]]
    - Isotropik (3x3) : sama seperti Sobel, bobot tengah sqrt(2)

    Kombinasi K1 & K2:
    1 = |K1| + |K2|
    2 = max(|K1|, |K2|)
    3 = (|K1| + |K2|) / 2
    4 = sqrt(K1^2 + K2^2)

    Operator Laplacian:
    - 5 titik     : [[0,-1,0], [-1,4,-1], [0,-1,0]]
    - 9 titik I   : [[-1,-1,-1], [-1,8,-1], [-1,-1,-1]]
    - 9 titik II  : [[-2,1,-2], [1,4,1], [-2,1,-2]]
"""

import math

SQRT2 = math.sqrt(2.0)

GRADIENTS = {
    "Roberts": (
        [[1.0, 0.0], [0.0, -1.0]],
        [[0.0, 1.0], [-1.0, 0.0]],
    ),
    "Prewitt": (
        [[-1.0, 0.0, 1.0], [-1.0, 0.0, 1.0], [-1.0, 0.0, 1.0]],
        [[-1.0, -1.0, -1.0], [0.0, 0.0, 0.0], [1.0, 1.0, 1.0]],
    ),
    "Sobel": (
        [[-1.0, 0.0, 1.0], [-2.0, 0.0, 2.0], [-1.0, 0.0, 1.0]],
        [[-1.0, -2.0, -1.0], [0.0, 0.0, 0.0], [1.0, 2.0, 1.0]],
    ),
    "Isotropik": (
        [[-1.0, 0.0, 1.0], [-SQRT2, 0.0, SQRT2], [-1.0, 0.0, 1.0]],
        [[-1.0, -SQRT2, -1.0], [0.0, 0.0, 0.0], [1.0, SQRT2, 1.0]],
    ),
}

LAPLACIANS = {
    "Laplacian 5 titik":    [[0.0, -1.0, 0.0], [-1.0, 4.0, -1.0], [0.0, -1.0, 0.0]],
    "Laplacian 9 titik I":  [[-1.0, -1.0, -1.0], [-1.0, 8.0, -1.0], [-1.0, -1.0, -1.0]],
    "Laplacian 9 titik II": [[-2.0, 1.0, -2.0], [1.0, 4.0, 1.0], [-2.0, 1.0, -2.0]],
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


def _korelasi_2d(matriks, kernel):
    """Menghitung SUM OF PRODUCTS antara matriks dan kernel dengan padding pantul."""
    tinggi = len(matriks)
    lebar = len(matriks[0])
    kh = len(kernel)
    kw = len(kernel[0])

    py_awal = (kh - 1) // 2
    px_awal = (kw - 1) // 2
    hasil = [[0.0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            total = 0.0
            for ky in range(kh):
                ys = _indeks_pantul(y + ky - py_awal, tinggi)
                for kx in range(kw):
                    xs = _indeks_pantul(x + kx - px_awal, lebar)
                    total += matriks[ys][xs] * kernel[ky][kx]
            hasil[y][x] = total

    return hasil


def hitung_komponen_gradien(matriks, operator="Sobel"):
    """
    Menghitung respons komponen gradien (gx_float, gy_float) untuk operator
    'Roberts', 'Prewitt', 'Sobel', atau 'Isotropik'.
    """
    if not matriks or not matriks[0]:
        return [], []
    if operator not in GRADIENTS:
        raise ValueError(f"Operator gradien tidak dikenal: {operator}")

    kx, ky = GRADIENTS[operator]
    gx = _korelasi_2d(matriks, kx)
    gy = _korelasi_2d(matriks, ky)
    return gx, gy


def gabung_gradien(gx, gy, method=4):
    """
    Menggabungkan dua matriks gradien float gx dan gy:
    method 1=|K1|+|K2|, 2=max(|K1|,|K2|), 3=(|K1|+|K2|)/2, 4=sqrt(K1^2+K2^2).
    """
    if method not in (1, 2, 3, 4):
        raise ValueError("Metode kombinasi gradien harus 1, 2, 3, atau 4.")
    if not gx or not gx[0]:
        return []
    tinggi = len(gx)
    lebar = len(gx[0])
    hasil = [[0.0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            ax = abs(gx[y][x])
            ay = abs(gy[y][x])
            if method == 1:
                hasil[y][x] = ax + ay
            elif method == 2:
                hasil[y][x] = ax if ax > ay else ay
            elif method == 3:
                hasil[y][x] = (ax + ay) / 2.0
            else:
                hasil[y][x] = math.sqrt(gx[y][x] ** 2 + gy[y][x] ** 2)

    return hasil


def edge_detection(matriks, operator="Sobel", combination=4):
    """
    Menjalankan deteksi tepi (gradien atau Laplacian) dan mengembalikan
    matriks integer 0..255 (round + klem).
    """
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])

    if operator in GRADIENTS:
        gx, gy = hitung_komponen_gradien(matriks, operator)
        mentah = gabung_gradien(gx, gy, combination)
    elif operator in LAPLACIANS:
        lap = _korelasi_2d(matriks, LAPLACIANS[operator])
        mentah = [[abs(lap[y][x]) for x in range(lebar)] for y in range(tinggi)]
    else:
        raise ValueError(f"Operator deteksi tepi tidak dikenal: {operator}")

    hasil = [[0] * lebar for _ in range(tinggi)]
    for y in range(tinggi):
        for x in range(lebar):
            v = round(mentah[y][x])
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
        print("  [" + ", ".join(f"{v:3d}" for v in baris) + "]")


if __name__ == "__main__":
    data_5x5 = [
        [250, 240, 200, 200, 180],
        [240, 200, 180, 150, 150],
        [180, 160, 160, 150, 120],
        [180, 140, 120, 120, 100],
        [160, 130, 100,  80,  60],
    ]

    print("=== DEMO DETEKSI TEPI (PDF hlm. 28-29) ===")
    cetak_matriks("Citra Asli (5x5)", data_5x5)

    for op in ("Roberts", "Prewitt", "Sobel", "Isotropik"):
        gx, gy = hitung_komponen_gradien(data_5x5, op)
        hasil_max = edge_detection(data_5x5, op, combination=2)
        hasil_mag = edge_detection(data_5x5, op, combination=4)
        print(f"\n{op} di pusat (2,2): |K1|={abs(gx[2][2]):.2f}, |K2|={abs(gy[2][2]):.2f}, "
              f"Max={hasil_max[2][2]}, Mag={hasil_mag[2][2]}")

    lap = edge_detection(data_5x5, "Laplacian 9 titik I")
    cetak_matriks("Hasil Laplacian 9 titik I", lap)
    print(f"\nLaplacian 9 titik I di pusat (2,2): {lap[2][2]}")
