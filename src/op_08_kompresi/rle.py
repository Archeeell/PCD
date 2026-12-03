"""
Spatial Compression — Run-Length Encoding / RLE (Lossless) — Pemampatan Citra.

Algoritma materi Pengolahan Citra (Idhawati Hestiningsih):
    1. Susun seluruh baris citra menjadi satu barisan piksel 1D (row-major).
    2. Hitung panjang kemunculan berurutan (run-length) untuk setiap nilai keabuan:
           (nilai_1, panjang_1), (nilai_2, panjang_2), ...
    3. Dekompresi mengulang setiap nilai sebanyak run-length-nya (lossless sempurna).
"""

import math


def _hitung_rms(matriks_asli, matriks_hasil):
    tinggi = len(matriks_asli)
    lebar = len(matriks_asli[0]) if tinggi > 0 else 0
    total = tinggi * lebar
    if total == 0:
        return 0.0
    jumlah_kuadrat = 0
    for y in range(tinggi):
        for x in range(lebar):
            diff = matriks_asli[y][x] - matriks_hasil[y][x]
            jumlah_kuadrat += diff * diff
    return math.sqrt(jumlah_kuadrat / total)


def _hitung_psnr(matriks_asli, matriks_hasil, sinyal_maks=255):
    rms = _hitung_rms(matriks_asli, matriks_hasil)
    if rms == 0.0:
        return float("inf")
    return 20.0 * math.log10(sinyal_maks / rms)


def _hitung_rasio(ukuran_asli, ukuran_kompresi):
    if ukuran_asli <= 0:
        return 0.0
    return 100.0 - (ukuran_kompresi / ukuran_asli * 100.0)


def rle_encode_data(data, max_run=None):
    """Mengubah barisan 1D menjadi list pasangan (nilai, run_length)."""
    if not data:
        return []

    pasangan = []
    nilai_aktif = data[0]
    panjang = 1

    for nilai in data[1:]:
        if nilai == nilai_aktif and (max_run is None or panjang < max_run):
            panjang += 1
        else:
            pasangan.append((nilai_aktif, panjang))
            nilai_aktif = nilai
            panjang = 1

    pasangan.append((nilai_aktif, panjang))
    return pasangan


def rle_decode_data(pasangan):
    """Mengembalikan list pasangan (nilai, run_length) menjadi barisan 1D."""
    hasil = []
    for nilai, panjang in pasangan:
        hasil.extend([nilai] * panjang)
    return hasil


def kompresi_rle(matriks, bit_per_piksel=8):
    """Kompresi & dekompresi matriks grayscale 2D menggunakan RLE."""
    if not matriks or not matriks[0]:
        return {
            "metode": "Run-Length Encoding / RLE (Lossless)",
            "citra_hasil": [],
            "pasangan": [],
            "jumlah_nilai_asli": 0,
            "jumlah_nilai_rle": 0,
            "rasio_nilai": 0.0,
            "bit_asli": 0,
            "bit_kompresi": 0,
            "rasio": 0.0,
            "rms": 0.0,
            "psnr": float("inf"),
        }

    tinggi = len(matriks)
    lebar = len(matriks[0])
    data_1d = [v for baris in matriks for v in baris]

    pasangan = rle_encode_data(data_1d)
    dec_1d = rle_decode_data(pasangan)
    citra_hasil = [dec_1d[y * lebar:(y + 1) * lebar] for y in range(tinggi)]

    total_piksel = tinggi * lebar
    jumlah_nilai_rle = len(pasangan) * 2
    bit_asli = total_piksel * bit_per_piksel

    if pasangan:
        maks_run = max(p[1] for p in pasangan)
        bit_count = max(8, maks_run.bit_length())
        bit_kompresi = len(pasangan) * (bit_per_piksel + bit_count)
    else:
        bit_kompresi = 0

    return {
        "metode": "Run-Length Encoding / RLE (Lossless)",
        "citra_hasil": citra_hasil,
        "pasangan": pasangan,
        "jumlah_nilai_asli": total_piksel,
        "jumlah_nilai_rle": jumlah_nilai_rle,
        "rasio_nilai": _hitung_rasio(total_piksel, jumlah_nilai_rle),
        "bit_asli": bit_asli,
        "bit_kompresi": bit_kompresi,
        "rasio": _hitung_rasio(bit_asli, bit_kompresi),
        "rms": _hitung_rms(matriks, citra_hasil),
        "psnr": _hitung_psnr(matriks, citra_hasil),
    }


if __name__ == "__main__":
    # Contoh persis dari materi PDF hlm. 38
    matriks_pdf = [
        [1, 2, 1, 1, 1, 1],
        [1, 3, 4, 4, 4, 4],
        [1, 1, 3, 3, 3, 5],
        [1, 1, 1, 1, 3, 3],
    ]

    print("=== DEMO KOMPRESI RLE (PDF hlm. 38) ===")
    hasil = kompresi_rle(matriks_pdf)
    print("Pasangan (nilai, run_length):", hasil["pasangan"])
    print(f"Jumlah elemen awal : {hasil['jumlah_nilai_asli']}")
    print(f"Jumlah elemen RLE  : {hasil['jumlah_nilai_rle']}")
    print(f"Lossless identik?  : {hasil['citra_hasil'] == matriks_pdf}")
