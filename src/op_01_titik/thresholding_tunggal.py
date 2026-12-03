"""
Pengambangan Tunggal (Single Thresholding) — Operasi Titik.

Rumus materi Pengolahan Citra (Idhawati Hestiningsih):
    Ko = 255 (putih), jika Ki >= ambang
    Ko = 0   (hitam), jika Ki < ambang
Mengubah citra skala keabuan menjadi citra biner dua nilai (0 dan 255).
"""


def apply_threshold(matriks, threshold_val):
    """
    Mengambangkan citra grayscale berdasarkan nilai ambang threshold_val.

    Alur kerja:
    1. Ambil ukuran citra: tinggi dan lebar.
    2. Siapkan matriks hasil kosong.
    3. Bandingkan tiap piksel Ki dengan threshold_val:
       - jika Ki >= threshold_val -> 255 (putih)
       - selain itu               -> 0   (hitam)
    """
    if not matriks or not matriks[0]:
        return []

    tinggi = len(matriks)
    lebar = len(matriks[0])
    hasil = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        for x in range(lebar):
            hasil[y][x] = 255 if matriks[y][x] >= threshold_val else 0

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

    ambang = 140  # contoh nilai ambang pada materi PDF hlm. 17
    print(f"=== DEMO PENGAMBANGAN TUNGGAL (T = {ambang}) ===")
    cetak_matriks("Citra Asli (5x5)", citra_uji)

    hasil_biner = apply_threshold(citra_uji, ambang)
    cetak_matriks(f"Hasil Thresholding (T={ambang})", hasil_biner)
