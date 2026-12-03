"""
Operasi Logika Citra (Logic Operations) — Operasi Berbasis Bingkai.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    1. C(x, y) = A(x, y) AND B(x, y)
    2. C(x, y) = A(x, y) OR  B(x, y)
    3. C(x, y) = A(x, y) XOR B(x, y)
    4. C(x, y) = A(x, y) SUB B(x, y)  -> A - B jika A >= B, selain itu 0
    5. C(x, y) = NOT A(x, y)

Setiap piksel diubah ke biner (1 jika nilai >= 128, 0 jika < 128),
dioperasikan secara logika, lalu dikembalikan ke 0 / 255 agar tampil sebagai biner 8-bit.
"""


def _ke_bit(nilai):
    """Konversi nilai keabuan 0..255 menjadi bit biner 0 atau 1 (ambang 128)."""
    return 1 if nilai >= 128 else 0


def logic_and(matriks_a, matriks_b):
    """Operasi logika AND antara citra A dan B (output 0/255)."""
    if not matriks_a or not matriks_a[0] or not matriks_b or not matriks_b[0]:
        return []
    tinggi = min(len(matriks_a), len(matriks_b))
    lebar = min(len(matriks_a[0]), len(matriks_b[0]))
    hasil = [[0] * lebar for _ in range(tinggi)]
    for y in range(tinggi):
        for x in range(lebar):
            hasil[y][x] = (_ke_bit(matriks_a[y][x]) & _ke_bit(matriks_b[y][x])) * 255
    return hasil


def logic_or(matriks_a, matriks_b):
    """Operasi logika OR antara citra A dan B (output 0/255)."""
    if not matriks_a or not matriks_a[0] or not matriks_b or not matriks_b[0]:
        return []
    tinggi = min(len(matriks_a), len(matriks_b))
    lebar = min(len(matriks_a[0]), len(matriks_b[0]))
    hasil = [[0] * lebar for _ in range(tinggi)]
    for y in range(tinggi):
        for x in range(lebar):
            hasil[y][x] = (_ke_bit(matriks_a[y][x]) | _ke_bit(matriks_b[y][x])) * 255
    return hasil


def logic_xor(matriks_a, matriks_b):
    """Operasi logika XOR antara citra A dan B (output 0/255)."""
    if not matriks_a or not matriks_a[0] or not matriks_b or not matriks_b[0]:
        return []
    tinggi = min(len(matriks_a), len(matriks_b))
    lebar = min(len(matriks_a[0]), len(matriks_b[0]))
    hasil = [[0] * lebar for _ in range(tinggi)]
    for y in range(tinggi):
        for x in range(lebar):
            hasil[y][x] = (_ke_bit(matriks_a[y][x]) ^ _ke_bit(matriks_b[y][x])) * 255
    return hasil


def logic_sub(matriks_a, matriks_b):
    """Operasi SUB pada biner: A - B jika A >= B, selain itu 0 (output 0/255)."""
    if not matriks_a or not matriks_a[0] or not matriks_b or not matriks_b[0]:
        return []
    tinggi = min(len(matriks_a), len(matriks_b))
    lebar = min(len(matriks_a[0]), len(matriks_b[0]))
    hasil = [[0] * lebar for _ in range(tinggi)]
    for y in range(tinggi):
        for x in range(lebar):
            a_bit = _ke_bit(matriks_a[y][x])
            b_bit = _ke_bit(matriks_b[y][x])
            hasil[y][x] = (a_bit - b_bit) * 255 if a_bit >= b_bit else 0
    return hasil


def logic_not(matriks_a):
    """Operasi logika NOT pada citra A (output 0/255)."""
    if not matriks_a or not matriks_a[0]:
        return []
    tinggi = len(matriks_a)
    lebar = len(matriks_a[0])
    hasil = [[0] * lebar for _ in range(tinggi)]
    for y in range(tinggi):
        for x in range(lebar):
            hasil[y][x] = (1 - _ke_bit(matriks_a[y][x])) * 255
    return hasil


def cetak_matriks(judul, matriks):
    """Mencetak matriks citra 2D secara rapi ke terminal."""
    print(f"\n{judul}:")
    for baris in matriks:
        print("  [" + ", ".join(f"{v:3d}" for v in baris) + "]")


if __name__ == "__main__":
    citra_a = [
        [255, 255,   0,   0],
        [255,   0, 255,   0],
    ]
    citra_b = [
        [255,   0, 255,   0],
        [255, 255,   0,   0],
    ]

    print("=== DEMO OPERASI LOGIKA CITRA ===")
    cetak_matriks("Citra A", citra_a)
    cetak_matriks("Citra B", citra_b)
    cetak_matriks("A AND B", logic_and(citra_a, citra_b))
    cetak_matriks("A OR  B", logic_or(citra_a, citra_b))
    cetak_matriks("A XOR B", logic_xor(citra_a, citra_b))
    cetak_matriks("A SUB B", logic_sub(citra_a, citra_b))
    cetak_matriks("NOT A",   logic_not(citra_a))
