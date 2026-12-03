"""
Quantizing Compression — Reduksi Derajat Keabuan (Lossy) — Pemampatan Citra.

Algoritma materi Pengolahan Citra (Idhawati Hestiningsih):
    1. Hitung histogram citra semula (jumlah total piksel = P).
    2. Bagi histogram menjadi n kelompok terurut sehingga tiap kelompok memuat
       sekitar P / n buah piksel.
    3. Petakan setiap level keabuan di dalam kelompok ke level baru 0 .. n-1,
       dan hitung nilai rekonstruksinya (centroid rata-rata tertimbang kelompok).
"""

import math


def _klem(nilai):
    if nilai < 0:
        return 0
    if nilai > 255:
        return 255
    return int(nilai)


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


def _kelompokkan_histogram(frek_terurut, jumlah_kelompok):
    """Membagi histogram terurut menjadi `jumlah_kelompok` grup (~P/n piksel per grup)."""
    n_level = len(frek_terurut)
    if n_level == 0:
        return []

    k_efektif = max(1, min(jumlah_kelompok, n_level))
    grup_list = []
    idx = 0
    sisa_piksel = sum(cnt for _, cnt in frek_terurut)

    for g in range(k_efektif):
        sisa_grup = k_efektif - g
        if sisa_grup == 1:
            grup_list.append(frek_terurut[idx:])
            break

        target = sisa_piksel / sisa_grup
        batas_akhir_maks = n_level - (sisa_grup - 1)
        akum = 0
        akhir_terbaik = idx + 1
        selisih_terbaik = None

        for j in range(idx, batas_akhir_maks):
            akum += frek_terurut[j][1]
            selisih = abs(akum - target)
            if selisih_terbaik is None or selisih < selisih_terbaik:
                selisih_terbaik = selisih
                akhir_terbaik = j + 1
            elif akum > target:
                break

        potongan = frek_terurut[idx:akhir_terbaik]
        grup_list.append(potongan)
        sisa_piksel -= sum(cnt for _, cnt in potongan)
        idx = akhir_terbaik

    return grup_list


def kompresi_kuantisasi(matriks, jumlah_kelompok=4, bit_awal=8):
    """
    Mereduksi derajat keabuan matriks 2D menjadi `jumlah_kelompok` level.
    """
    if jumlah_kelompok < 2 or jumlah_kelompok > 256:
        raise ValueError("Jumlah kelompok kuantisasi harus antara 2 s.d. 256.")
    if not matriks or not matriks[0]:
        return {
            "metode": f"Quantizing Compression ({jumlah_kelompok} level, Lossy)",
            "citra_hasil": [],
            "matriks_terkuantisasi": [],
            "tabel_kelompok": [],
            "bit_baru": 1,
            "bit_asli": 0,
            "bit_kompresi": 0,
            "rasio": 0.0,
            "rms": 0.0,
            "psnr": float("inf"),
        }

    tinggi = len(matriks)
    lebar = len(matriks[0])

    # Langkah 1: Hitung histogram
    hist = {}
    for y in range(tinggi):
        for x in range(lebar):
            v = matriks[y][x]
            hist[v] = hist.get(v, 0) + 1

    # Langkah 2: Kelompokkan histogram menjadi jumlah_kelompok grup (~P/n piksel)
    frek_terurut = sorted(hist.items(), key=lambda kv: kv[0])
    grup_list = _kelompokkan_histogram(frek_terurut, jumlah_kelompok)

    # Langkah 3: Bangun LUT indeks kelompok (0..k-1) dan nilai rekonstruksi
    lut_indeks = {}
    lut_rekonstruksi = {}
    tabel_kelompok = []

    for idx_baru, potongan in enumerate(grup_list):
        total_cnt = sum(cnt for _, cnt in potongan)
        total_bobot = sum(lvl * cnt for lvl, cnt in potongan)
        nilai_rek = _klem(round(total_bobot / total_cnt)) if total_cnt > 0 else 0
        level_lama = [lvl for lvl, _ in potongan]

        for lvl in level_lama:
            lut_indeks[lvl] = idx_baru
            lut_rekonstruksi[lvl] = nilai_rek

        tabel_kelompok.append({
            "kelompok": idx_baru + 1,
            "nilai_lama": level_lama,
            "jumlah_piksel": total_cnt,
            "nilai_baru": idx_baru,
            "nilai_rekonstruksi": nilai_rek,
        })

    matriks_indeks = [[lut_indeks[matriks[y][x]] for x in range(lebar)] for y in range(tinggi)]
    citra_hasil = [[lut_rekonstruksi[matriks[y][x]] for x in range(lebar)] for y in range(tinggi)]

    total_piksel = tinggi * lebar
    bit_baru = max(1, math.ceil(math.log2(jumlah_kelompok)))
    bit_asli = total_piksel * bit_awal
    bit_kompresi = total_piksel * bit_baru

    return {
        "metode": f"Quantizing Compression ({jumlah_kelompok} level, Lossy)",
        "citra_hasil": citra_hasil,
        "matriks_terkuantisasi": matriks_indeks,
        "tabel_kelompok": tabel_kelompok,
        "bit_baru": bit_baru,
        "bit_asli": bit_asli,
        "bit_kompresi": bit_kompresi,
        "rasio": _hitung_rasio(bit_asli, bit_kompresi),
        "rms": _hitung_rms(matriks, citra_hasil),
        "psnr": _hitung_psnr(matriks, citra_hasil),
    }


if __name__ == "__main__":
    # Contoh persis dari materi PDF hlm. 38-40 (5x13, 4-bit -> 2-bit / 4 kelompok)
    matriks_pdf = [
        [2, 9, 6, 4, 8, 2, 6, 3, 8, 5, 9, 3, 7],
        [3, 8, 5, 4, 7, 6, 3, 8, 2, 8, 4, 7, 3],
        [3, 8, 4, 7, 4, 9, 2, 3, 8, 2, 7, 4, 9],
        [3, 9, 4, 7, 2, 7, 6, 2, 1, 6, 5, 3, 0],
        [2, 0, 4, 3, 8, 9, 5, 4, 7, 1, 2, 8, 3],
    ]

    print("=== DEMO QUANTIZING COMPRESSION (PDF hlm. 38-40) ===")
    hasil = kompresi_kuantisasi(matriks_pdf, jumlah_kelompok=4, bit_awal=4)

    print("\nTabel Pengelompokan:")
    for row in hasil["tabel_kelompok"]:
        print(f"  Kelompok {row['kelompok']} | Level lama={row['nilai_lama']} "
              f"(n={row['jumlah_piksel']}) -> Level baru={row['nilai_baru']}")

    print("\nMatriks Terkuantisasi (0..3):")
    for baris in hasil["matriks_terkuantisasi"]:
        print(" ", baris)

    print(f"\nRasio kompresi (4-bit -> 2-bit): {hasil['rasio']:.2f}% | PSNR={hasil['psnr']:.2f} dB")
