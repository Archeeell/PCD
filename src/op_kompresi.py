"""Operasi Pemampatan Citra (Image Compression).

Mencakup materi Pengolahan Citra Digital (Idhawati Hestiningsih):
1. Statistical Compression — Metode Huffman (Lossless)
2. Spatial Compression — Run-Length Encoding / RLE (Lossless)
3. Kombinasi RLE + Huffman (Lossless)
4. Quantizing Compression — Pengurangan Derajat Keabuan (Lossy)
5. Metrik Evaluasi: RMS, PSNR (dB), dan Rasio Kompresi (%)

100% Python murni: tanpa numpy, cv2, scipy, atau modul pemrosesan PIL.
"""

import heapq
import math
import os
import struct

if __package__ in (None, ""):
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from src.utils import (PROJECT_DIR, Citra, buat_kosong, klem,
                           load_image, simpan_pil,
                           display_comparison, prompt_int, run_standalone)
    from src.op_titik import convert_color
else:
    from .utils import (PROJECT_DIR, Citra, buat_kosong, klem,
                        load_image, simpan_pil,
                        display_comparison, prompt_int, run_standalone)
    from .op_titik import convert_color


# ---------------------------------------------------------------------------
# Metrik Kualitas & Kompresi (RMS, PSNR, Rasio Kompresi)
# ---------------------------------------------------------------------------

def hitung_rms(citra_asli, citra_kompresi):
    """
    Hitung Root Mean Square (RMS) error antara citra asli dan hasil dekompresi:
        rms = sqrt( (1 / (tinggi * lebar * kanal)) * sum((f - f')^2) )
    """
    if (citra_asli.lebar != citra_kompresi.lebar or
            citra_asli.tinggi != citra_kompresi.tinggi or
            len(citra_asli.kanal) != len(citra_kompresi.kanal)):
        raise ValueError("Dimensi atau jumlah kanal citra tidak sama untuk perhitungan RMS.")

    n_kanal = len(citra_asli.kanal)
    total_elemen = citra_asli.lebar * citra_asli.tinggi * n_kanal
    if total_elemen == 0:
        return 0.0

    jumlah_kuadrat = 0
    for c in range(n_kanal):
        k_a = citra_asli.kanal[c]
        k_b = citra_kompresi.kanal[c]
        for y in range(citra_asli.tinggi):
            row_a = k_a[y]
            row_b = k_b[y]
            for x in range(citra_asli.lebar):
                diff = row_a[x] - row_b[x]
                jumlah_kuadrat += diff * diff

    return math.sqrt(jumlah_kuadrat / total_elemen)


def hitung_psnr(citra_asli, citra_kompresi, sinyal_maks=255):
    """
    Hitung Peak Signal-to-Noise Ratio (PSNR) dalam desibel (dB):
        PSNR = 20 * log10(b / rms)
    Mengembalikan float('inf') jika rms == 0 (kompresi lossless sempurna).
    """
    rms = hitung_rms(citra_asli, citra_kompresi)
    if rms == 0.0:
        return float("inf")
    return 20.0 * math.log10(sinyal_maks / rms)


def hitung_rasio_kompresi(ukuran_asli, ukuran_kompresi):
    """
    Hitung rasio kompresi (%) sesuai rumus materi:
        Ratio = 100% - (ukuran_kompresi / ukuran_asli * 100%)
    """
    if ukuran_asli <= 0:
        return 0.0
    return 100.0 - (ukuran_kompresi / ukuran_asli * 100.0)


def _ratakan_kanal(kanal_2d):
    """Ubah matriks 2D [y][x] menjadi list 1D row-major."""
    return [nilai for baris in kanal_2d for nilai in baris]


def _bentuk_kanal(data_1d, lebar, tinggi):
    """Ubah list 1D row-major menjadi matriks 2D [y][x]."""
    return [list(data_1d[y * lebar:(y + 1) * lebar]) for y in range(tinggi)]


# ---------------------------------------------------------------------------
# 1. Statistical Compression — Metode Huffman (Lossless)
# ---------------------------------------------------------------------------

class _SimpulHuffman:
    """Simpul pohon biner Huffman."""
    __slots__ = ("simbol", "frekuensi", "kiri", "kanan")

    def __init__(self, simbol, frekuensi, kiri=None, kanan=None):
        self.simbol = simbol
        self.frekuensi = frekuensi
        self.kiri = kiri
        self.kanan = kanan


def hitung_frekuensi(data):
    """Hitung frekuensi kemunculan tiap simbol dalam urutan 1D."""
    frek = {}
    for s in data:
        frek[s] = frek.get(s, 0) + 1
    return frek


def bangun_pohon_huffman(frekuensi_map):
    """
    Bangun pohon biner Huffman dari dict {simbol: frekuensi}.
    Sesuai algoritma materi:
    - Urutkan menaik berdasarkan frekuensi.
    - Gabung 2 simpul terkecil; frekuensi lebih kecil di sisi kiri.
    """
    if not frekuensi_map:
        return None

    # Urutkan deterministik berdasarkan (frekuensi, simbol)
    item_urut = sorted(frekuensi_map.items(), key=lambda kv: (kv[1], kv[0]))
    heap = []
    urutan = 0
    for simbol, frek in item_urut:
        simpul = _SimpulHuffman(simbol, frek)
        heapq.heappush(heap, (frek, urutan, simpul))
        urutan += 1

    while len(heap) > 1:
        f_kiri, _, simpul_kiri = heapq.heappop(heap)
        f_kanan, _, simpul_kanan = heapq.heappop(heap)
        gabung = _SimpulHuffman(
            None,
            f_kiri + f_kanan,
            kiri=simpul_kiri,
            kanan=simpul_kanan,
        )
        heapq.heappush(heap, (gabung.frekuensi, urutan, gabung))
        urutan += 1

    return heap[0][2]


def bangun_tabel_kode_huffman(akar):
    """
    Telusuri pohon biner Huffman dari akar ke daun.
    Sisi kiri diberi label '0', sisi kanan diberi label '1'.
    Mengembalikan dict {simbol: kode_bitstring}.
    """
    if akar is None:
        return {}

    tabel = {}
    if akar.kiri is None and akar.kanan is None:
        tabel[akar.simbol] = "0"
        return tabel

    def _telusur(simpul, prefiks):
        if simpul.kiri is None and simpul.kanan is None:
            tabel[simpul.simbol] = prefiks
            return
        if simpul.kiri is not None:
            _telusur(simpul.kiri, prefiks + "0")
        if simpul.kanan is not None:
            _telusur(simpul.kanan, prefiks + "1")

    _telusur(akar, "")
    return tabel


def huffman_encode_data(data):
    """
    Kompresi urutan simbol 1D menggunakan metode Huffman.
    Mengembalikan dict: bitstream, tabel_kode, pohon, frekuensi, jumlah_simbol.
    """
    frek = hitung_frekuensi(data)
    pohon = bangun_pohon_huffman(frek)
    tabel_kode = bangun_tabel_kode_huffman(pohon)
    bitstream = "".join(tabel_kode[s] for s in data)
    return {
        "bitstream": bitstream,
        "tabel_kode": tabel_kode,
        "pohon": pohon,
        "frekuensi": frek,
        "jumlah_simbol": len(data),
    }


def huffman_decode_data(bitstream, pohon, jumlah_simbol=None):
    """Dekode bitstream Huffman kembali menjadi list simbol 1D."""
    if pohon is None or (jumlah_simbol is not None and jumlah_simbol == 0):
        return []

    if pohon.kiri is None and pohon.kanan is None:
        n = len(bitstream) if jumlah_simbol is None else jumlah_simbol
        return [pohon.simbol] * n

    hasil = []
    curr = pohon
    for bit in bitstream:
        curr = curr.kiri if bit == "0" else curr.kanan
        if curr.kiri is None and curr.kanan is None:
            hasil.append(curr.simbol)
            curr = pohon
            if jumlah_simbol is not None and len(hasil) == jumlah_simbol:
                break
    return hasil


def kompresi_huffman(citra, bit_per_piksel=8):
    """
    Kompresi citra (L atau RGB) dengan metode Huffman per kanal.
    Mengembalikan dict berisi hasil encode per kanal, citra_dekompresi,
    ukuran bit asli & kompresi, rasio kompresi, RMS, dan PSNR.
    """
    kanal_dekompresi = []
    detail_kanal = []
    total_bit_kompresi = 0

    for c in range(len(citra.kanal)):
        data_1d = _ratakan_kanal(citra.kanal[c])
        enc = huffman_encode_data(data_1d)
        dec_1d = huffman_decode_data(enc["bitstream"], enc["pohon"], enc["jumlah_simbol"])
        kanal_dekompresi.append(_bentuk_kanal(dec_1d, citra.lebar, citra.tinggi))
        total_bit_kompresi += len(enc["bitstream"])
        detail_kanal.append(enc)

    citra_hasil = Citra(citra.lebar, citra.tinggi, citra.mode, kanal_dekompresi)
    total_piksel = citra.lebar * citra.tinggi * len(citra.kanal)
    bit_asli = total_piksel * bit_per_piksel
    rasio = hitung_rasio_kompresi(bit_asli, total_bit_kompresi)
    rms = hitung_rms(citra, citra_hasil)
    psnr = hitung_psnr(citra, citra_hasil)

    return {
        "metode": "Huffman (Lossless)",
        "citra_hasil": citra_hasil,
        "detail_kanal": detail_kanal,
        "bit_asli": bit_asli,
        "bit_kompresi": total_bit_kompresi,
        "rasio": rasio,
        "rms": rms,
        "psnr": psnr,
    }


# ---------------------------------------------------------------------------
# 2. Spatial Compression — Run-Length Encoding / RLE (Lossless)
# ---------------------------------------------------------------------------

def rle_encode_data(data, max_run=None):
    """
    Encode urutan nilai 1D menjadi daftar pasangan (nilai, run_length).
    Jika max_run diberikan (misal 255 untuk 8-bit), run lebih panjang dipecah.
    """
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
    """Decode daftar pasangan (nilai, run_length) kembali menjadi list 1D."""
    hasil = []
    for nilai, panjang in pasangan:
        hasil.extend([nilai] * panjang)
    return hasil


def rle_ke_barisan(pasangan):
    """Ubah daftar pasangan [(nilai, run_length), ...] menjadi list nilai datar."""
    barisan = []
    for nilai, panjang in pasangan:
        barisan.append(nilai)
        barisan.append(panjang)
    return barisan


def barisan_ke_rle(barisan):
    """Ubah list datar [nilai, run_length, ...] kembali ke daftar pasangan."""
    if len(barisan) % 2 != 0:
        raise ValueError("Panjang barisan RLE harus genap.")
    return [(barisan[i], barisan[i + 1]) for i in range(0, len(barisan), 2)]


def kompresi_rle(citra, bit_per_piksel=8):
    """
    Kompresi citra (L atau RGB) dengan metode Run-Length Encoding (RLE) per kanal.
    Menghitung jumlah nilai awal vs nilai RLE (2 per pasangan) serta ukuran bit
    dengan panjang counter minimum 8 bit per run.
    """
    kanal_dekompresi = []
    pasangan_kanal = []
    total_nilai_rle = 0
    total_bit_kompresi = 0

    for c in range(len(citra.kanal)):
        data_1d = _ratakan_kanal(citra.kanal[c])
        pasangan = rle_encode_data(data_1d)
        dec_1d = rle_decode_data(pasangan)
        kanal_dekompresi.append(_bentuk_kanal(dec_1d, citra.lebar, citra.tinggi))
        pasangan_kanal.append(pasangan)

        total_nilai_rle += len(pasangan) * 2
        if pasangan:
            maks_run = max(p[1] for p in pasangan)
            bit_count = max(8, maks_run.bit_length())
            total_bit_kompresi += len(pasangan) * (bit_per_piksel + bit_count)

    citra_hasil = Citra(citra.lebar, citra.tinggi, citra.mode, kanal_dekompresi)
    total_piksel = citra.lebar * citra.tinggi * len(citra.kanal)
    bit_asli = total_piksel * bit_per_piksel
    rasio_nilai = hitung_rasio_kompresi(total_piksel, total_nilai_rle)
    rasio_bit = hitung_rasio_kompresi(bit_asli, total_bit_kompresi)
    rms = hitung_rms(citra, citra_hasil)
    psnr = hitung_psnr(citra, citra_hasil)

    return {
        "metode": "Run-Length Encoding / RLE (Lossless)",
        "citra_hasil": citra_hasil,
        "pasangan_kanal": pasangan_kanal,
        "jumlah_nilai_asli": total_piksel,
        "jumlah_nilai_rle": total_nilai_rle,
        "rasio_nilai": rasio_nilai,
        "bit_asli": bit_asli,
        "bit_kompresi": total_bit_kompresi,
        "rasio": rasio_bit,
        "rms": rms,
        "psnr": psnr,
    }


# ---------------------------------------------------------------------------
# 3. Kombinasi RLE + Huffman (Lossless)
# ---------------------------------------------------------------------------

def kompresi_rle_huffman(citra, bit_per_piksel=8):
    """
    Kompresi gabungan sesuai materi: lakukan RLE terlebih dahulu, lalu hasil
    barisan RLE dikompresi lagi menggunakan metode Huffman.
    """
    kanal_dekompresi = []
    detail_kanal = []
    total_nilai_rle = 0
    total_bit_kompresi = 0

    for c in range(len(citra.kanal)):
        data_1d = _ratakan_kanal(citra.kanal[c])
        pasangan_rle = rle_encode_data(data_1d)
        barisan_rle = rle_ke_barisan(pasangan_rle)
        enc_huff = huffman_encode_data(barisan_rle)

        # Dekompresi berurutan: Huffman decode -> RLE decode
        dec_barisan = huffman_decode_data(
            enc_huff["bitstream"],
            enc_huff["pohon"],
            enc_huff["jumlah_simbol"],
        )
        dec_pasangan = barisan_ke_rle(dec_barisan)
        dec_1d = rle_decode_data(dec_pasangan)

        kanal_dekompresi.append(_bentuk_kanal(dec_1d, citra.lebar, citra.tinggi))
        total_nilai_rle += len(barisan_rle)
        total_bit_kompresi += len(enc_huff["bitstream"])
        detail_kanal.append({
            "pasangan_rle": pasangan_rle,
            "barisan_rle": barisan_rle,
            "huffman": enc_huff,
        })

    citra_hasil = Citra(citra.lebar, citra.tinggi, citra.mode, kanal_dekompresi)
    total_piksel = citra.lebar * citra.tinggi * len(citra.kanal)
    bit_asli = total_piksel * bit_per_piksel
    rasio = hitung_rasio_kompresi(bit_asli, total_bit_kompresi)
    rms = hitung_rms(citra, citra_hasil)
    psnr = hitung_psnr(citra, citra_hasil)

    return {
        "metode": "Kombinasi RLE + Huffman (Lossless)",
        "citra_hasil": citra_hasil,
        "detail_kanal": detail_kanal,
        "jumlah_nilai_rle": total_nilai_rle,
        "bit_asli": bit_asli,
        "bit_kompresi": total_bit_kompresi,
        "rasio": rasio,
        "rms": rms,
        "psnr": psnr,
    }


# ---------------------------------------------------------------------------
# 4. Quantizing Compression — Reduksi Derajat Keabuan (Lossy)
# ---------------------------------------------------------------------------

def _kelompokkan_histogram(frek_terurut, jumlah_kelompok):
    """
    Kelompokkan level keabuan terurut menjadi `jumlah_kelompok` grup dengan
    target jumlah piksel mendekati sisa_piksel / sisa_kelompok pada tiap grup.
    frek_terurut: list[(level, jumlah_piksel)] dengan level terurut menaik.
    Mengembalikan list[list[(level, jumlah_piksel)]].
    """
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
                # Setelah melewati target dan selisih mulai membesar, berhenti
                break

        potongan = frek_terurut[idx:akhir_terbaik]
        grup_list.append(potongan)
        sisa_piksel -= sum(cnt for _, cnt in potongan)
        idx = akhir_terbaik

    return grup_list


def _kuantisasi_kanal(kanal_2d, jumlah_kelompok):
    """
    Terapkan algoritma quantizing compression pada satu kanal 2D:
    1. Hitung histogram kanal.
    2. Kelompokkan level aktif menjadi `jumlah_kelompok` grup (~P/n piksel).
    3. Petakan ke indeks kelompok 0..k-1 dan nilai rekonstruksi (centroid).
    """
    tinggi = len(kanal_2d)
    lebar = len(kanal_2d[0]) if tinggi > 0 else 0

    hist = {}
    for y in range(tinggi):
        row = kanal_2d[y]
        for x in range(lebar):
            v = row[x]
            hist[v] = hist.get(v, 0) + 1

    frek_terurut = sorted(hist.items(), key=lambda kv: kv[0])
    grup_list = _kelompokkan_histogram(frek_terurut, jumlah_kelompok)

    lut_indeks = {}
    lut_rekonstruksi = {}
    tabel_kelompok = []

    for idx_baru, potongan in enumerate(grup_list):
        total_cnt = sum(cnt for _, cnt in potongan)
        total_bobot = sum(lvl * cnt for lvl, cnt in potongan)
        nilai_rek = klem(round(total_bobot / total_cnt)) if total_cnt > 0 else 0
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

    matriks_indeks = [
        [lut_indeks[kanal_2d[y][x]] for x in range(lebar)]
        for y in range(tinggi)
    ]
    kanal_rek = [
        [lut_rekonstruksi[kanal_2d[y][x]] for x in range(lebar)]
        for y in range(tinggi)
    ]

    return matriks_indeks, kanal_rek, tabel_kelompok


def kompresi_kuantisasi(citra, jumlah_kelompok=4, bit_awal=8):
    """
    Kompresi citra lossy dengan Quantizing Compression (reduksi derajat keabuan
    menjadi `jumlah_kelompok` tingkat).
    Mengembalikan dict berisi citra_hasil (rekonstruksi 0-255),
    matriks_terkuantisasi (0..n-1 per kanal), tabel_kelompok per kanal,
    bit_asli, bit_kompresi, rasio, rms, dan psnr.
    """
    if jumlah_kelompok < 2 or jumlah_kelompok > 256:
        raise ValueError("Jumlah kelompok kuantisasi harus antara 2 s.d. 256.")

    kanal_rek = []
    matriks_kuantisasi = []
    tabel_kanal = []

    for c in range(len(citra.kanal)):
        m_idx, k_rek, tabel = _kuantisasi_kanal(citra.kanal[c], jumlah_kelompok)
        matriks_kuantisasi.append(m_idx)
        kanal_rek.append(k_rek)
        tabel_kanal.append(tabel)

    citra_hasil = Citra(citra.lebar, citra.tinggi, citra.mode, kanal_rek)
    total_piksel = citra.lebar * citra.tinggi * len(citra.kanal)
    bit_baru = max(1, math.ceil(math.log2(jumlah_kelompok)))
    bit_asli = total_piksel * bit_awal
    bit_kompresi = total_piksel * bit_baru
    rasio = hitung_rasio_kompresi(bit_asli, bit_kompresi)
    rms = hitung_rms(citra, citra_hasil)
    psnr = hitung_psnr(citra, citra_hasil)

    return {
        "metode": f"Quantizing Compression ({jumlah_kelompok} level, Lossy)",
        "citra_hasil": citra_hasil,
        "matriks_terkuantisasi": matriks_kuantisasi,
        "tabel_kanal": tabel_kanal,
        "jumlah_kelompok": jumlah_kelompok,
        "bit_baru": bit_baru,
        "bit_asli": bit_asli,
        "bit_kompresi": bit_kompresi,
        "rasio": rasio,
        "rms": rms,
        "psnr": psnr,
    }


# ---------------------------------------------------------------------------
# Serialisasi File Biner (.bin) untuk Pipeline .bmp -> .bin -> .bmp
# ---------------------------------------------------------------------------

_MAGIC_BIN = b"PCD1"


def _pack_bitstream(bitstring):
    """Kemas string bit ('0'/'1') menjadi bytes (8 bit per byte) beserta panjang bit asli."""
    bit_len = len(bitstring)
    if bit_len == 0:
        return b"", 0
    pad = (-bit_len) % 8
    padded = bitstring + ("0" * pad)
    byte_len = len(padded) // 8
    packed = int(padded, 2).to_bytes(byte_len, "big")
    return packed, bit_len


def _unpack_bitstream(data, bit_len):
    """Bongkar bytes menjadi string bit ('0'/'1') sepanjang bit_len."""
    if bit_len == 0 or not data:
        return ""
    bits = "".join(f"{b:08b}" for b in data)
    return bits[:bit_len]


def _identifikasi_metode(hasil):
    """Petakan hasil kompresi dict ke ID metode biner (1..4)."""
    metode = hasil["metode"]
    if metode.startswith("Huffman"):
        return 1
    if metode.startswith("Run-Length"):
        return 2
    if metode.startswith("Kombinasi RLE + Huffman"):
        return 3
    if metode.startswith("Quantizing"):
        return 4
    raise ValueError(f"Metode kompresi tidak dikenali untuk ekspor .bin: {metode}")


def simpan_ke_bin(hasil, filepath):
    """Simpan hasil pemampatan (header + metadata rekonstruksi + payload) ke file .bin."""
    citra = hasil["citra_hasil"]
    metode_id = _identifikasi_metode(hasil)
    mode_flag = 0 if citra.mode == "L" else 1

    buf = bytearray()
    buf.extend(struct.pack("<4sBIIB", _MAGIC_BIN, metode_id, citra.lebar, citra.tinggi, mode_flag))

    if metode_id == 1:
        for enc in hasil["detail_kanal"]:
            frek = enc["frekuensi"]
            buf.extend(struct.pack("<H", len(frek)))
            for simbol, cnt in sorted(frek.items()):
                buf.extend(struct.pack("<BI", simbol, cnt))
            packed, bit_len = _pack_bitstream(enc["bitstream"])
            buf.extend(struct.pack("<III", enc["jumlah_simbol"], bit_len, len(packed)))
            buf.extend(packed)

    elif metode_id == 2:
        for pasangan in hasil["pasangan_kanal"]:
            buf.extend(struct.pack("<I", len(pasangan)))
            for nilai, panjang in pasangan:
                buf.extend(struct.pack("<BI", nilai, panjang))

    elif metode_id == 3:
        for det in hasil["detail_kanal"]:
            enc = det["huffman"]
            frek = enc["frekuensi"]
            buf.extend(struct.pack("<I", len(frek)))
            for simbol, cnt in sorted(frek.items()):
                buf.extend(struct.pack("<II", simbol, cnt))
            packed, bit_len = _pack_bitstream(enc["bitstream"])
            buf.extend(struct.pack("<III", enc["jumlah_simbol"], bit_len, len(packed)))
            buf.extend(packed)

    elif metode_id == 4:
        bit_baru = hasil["bit_baru"]
        buf.extend(struct.pack("<B", bit_baru))
        fmt_idx = f"0{bit_baru}b"
        for m_idx, tabel in zip(hasil["matriks_terkuantisasi"], hasil["tabel_kanal"]):
            buf.extend(struct.pack("<H", len(tabel)))
            for row in tabel:
                buf.extend(struct.pack("<B", row["nilai_rekonstruksi"]))
            bitstring = "".join(format(idx, fmt_idx) for baris in m_idx for idx in baris)
            packed, bit_len = _pack_bitstream(bitstring)
            buf.extend(struct.pack("<II", bit_len, len(packed)))
            buf.extend(packed)

    os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
    with open(filepath, "wb") as f:
        f.write(buf)
    return len(buf)


def muat_dari_bin(filepath):
    """Baca file .bin dan decode kembali menjadi objek Citra."""
    with open(filepath, "rb") as f:
        data = f.read()

    offset = 0
    magic, metode_id, lebar, tinggi, mode_flag = struct.unpack_from("<4sBIIB", data, offset)
    offset += struct.calcsize("<4sBIIB")
    if magic != _MAGIC_BIN:
        raise ValueError(f"Format file .bin tidak valid: {filepath}")

    mode = "L" if mode_flag == 0 else "RGB"
    n_kanal = 1 if mode == "L" else 3
    kanal_hasil = []

    if metode_id == 1:
        for _ in range(n_kanal):
            (n_sym,) = struct.unpack_from("<H", data, offset)
            offset += 2
            frek = {}
            for _ in range(n_sym):
                simbol, cnt = struct.unpack_from("<BI", data, offset)
                offset += 5
                frek[simbol] = cnt
            jumlah_simbol, bit_len, byte_len = struct.unpack_from("<III", data, offset)
            offset += 12
            packed = data[offset:offset + byte_len]
            offset += byte_len
            pohon = bangun_pohon_huffman(frek)
            bitstream = _unpack_bitstream(packed, bit_len)
            dec_1d = huffman_decode_data(bitstream, pohon, jumlah_simbol)
            kanal_hasil.append(_bentuk_kanal(dec_1d, lebar, tinggi))

    elif metode_id == 2:
        for _ in range(n_kanal):
            (n_pairs,) = struct.unpack_from("<I", data, offset)
            offset += 4
            pasangan = []
            for _ in range(n_pairs):
                nilai, panjang = struct.unpack_from("<BI", data, offset)
                offset += 5
                pasangan.append((nilai, panjang))
            dec_1d = rle_decode_data(pasangan)
            kanal_hasil.append(_bentuk_kanal(dec_1d, lebar, tinggi))

    elif metode_id == 3:
        for _ in range(n_kanal):
            (n_sym,) = struct.unpack_from("<I", data, offset)
            offset += 4
            frek = {}
            for _ in range(n_sym):
                simbol, cnt = struct.unpack_from("<II", data, offset)
                offset += 8
                frek[simbol] = cnt
            jumlah_simbol, bit_len, byte_len = struct.unpack_from("<III", data, offset)
            offset += 12
            packed = data[offset:offset + byte_len]
            offset += byte_len
            pohon = bangun_pohon_huffman(frek)
            bitstream = _unpack_bitstream(packed, bit_len)
            dec_barisan = huffman_decode_data(bitstream, pohon, jumlah_simbol)
            dec_pasangan = barisan_ke_rle(dec_barisan)
            dec_1d = rle_decode_data(dec_pasangan)
            kanal_hasil.append(_bentuk_kanal(dec_1d, lebar, tinggi))

    elif metode_id == 4:
        (bit_baru,) = struct.unpack_from("<B", data, offset)
        offset += 1
        total_piksel_kanal = lebar * tinggi
        for _ in range(n_kanal):
            (n_grup,) = struct.unpack_from("<H", data, offset)
            offset += 2
            rek_vals = list(struct.unpack_from(f"<{n_grup}B", data, offset))
            offset += n_grup
            bit_len, byte_len = struct.unpack_from("<II", data, offset)
            offset += 8
            packed = data[offset:offset + byte_len]
            offset += byte_len
            bitstring = _unpack_bitstream(packed, bit_len)
            dec_1d = [
                rek_vals[int(bitstring[i * bit_baru:(i + 1) * bit_baru], 2)]
                for i in range(total_piksel_kanal)
            ]
            kanal_hasil.append(_bentuk_kanal(dec_1d, lebar, tinggi))

    else:
        raise ValueError(f"ID metode tidak dikenal pada file .bin: {metode_id}")

    return Citra(lebar, tinggi, mode, kanal_hasil)


# ---------------------------------------------------------------------------
# Utilitas Cetak Laporan & Menu Interaktif (NoMain)
# ---------------------------------------------------------------------------

def _cetak_ringkasan(hasil):
    psnr_str = "tak hingga (Lossless Sempurna)" if math.isinf(hasil["psnr"]) else f"{hasil['psnr']:.2f} dB"
    byte_asli = hasil["bit_asli"] / 8.0
    byte_komp = hasil["bit_kompresi"] / 8.0

    print("\n" + "=" * 62)
    print(f"  HASIL PEMAMPATAN: {hasil['metode']}")
    print("=" * 62)
    print(f"  Ukuran Asli     : {hasil['bit_asli']:,} bit ({byte_asli:,.2f} byte)")
    print(f"  Ukuran Kompresi : {hasil['bit_kompresi']:,} bit ({byte_komp:,.2f} byte)")
    print(f"  Rasio Kompresi  : {hasil['rasio']:.2f}%")
    print(f"  RMS Error       : {hasil['rms']:.4f}")
    print(f"  PSNR            : {psnr_str}")
    print("=" * 62)


def _cetak_sampel_huffman(detail_kanal, maks_baris=15):
    for c_idx, enc in enumerate(detail_kanal):
        judul = f"Kanal {c_idx}" if len(detail_kanal) > 1 else "Grayscale"
        tabel = enc["tabel_kode"]
        frek = enc["frekuensi"]
        item_urut = sorted(tabel.items(), key=lambda kv: (-frek[kv[0]], kv[0]))

        print(f"\n--- Tabel Kode Huffman ({judul}, {len(item_urut)} simbol unik) ---")
        print(f"  {'Simbol':<10} | {'Frekuensi':<10} | {'Panjang':<8} | {'Kode Huffman'}")
        print("  " + "-" * 52)
        for simbol, kode in item_urut[:maks_baris]:
            print(f"  {str(simbol):<10} | {frek[simbol]:<10} | {len(kode):<8} | {kode}")
        if len(item_urut) > maks_baris:
            print(f"  ... ({len(item_urut) - maks_baris} simbol lainnya)")


def _cetak_sampel_rle(pasangan_kanal, maks_item=15):
    for c_idx, pasangan in enumerate(pasangan_kanal):
        judul = f"Kanal {c_idx}" if len(pasangan_kanal) > 1 else "Grayscale"
        print(f"\n--- Sampel Pasangan RLE ({judul}, total {len(pasangan)} run) ---")
        sampel = " ".join(f"({v},{n})" for v, n in pasangan[:maks_item])
        print(f"  {sampel}" + (" ..." if len(pasangan) > maks_item else ""))


def _cetak_tabel_kuantisasi(tabel_kanal):
    for c_idx, tabel in enumerate(tabel_kanal):
        judul = f"Kanal {c_idx}" if len(tabel_kanal) > 1 else "Grayscale"
        print(f"\n--- Tabel Kelompok Kuantisasi ({judul}) ---")
        print(f"  {'Kelompok':<9} | {'Level Baru':<10} | {'Rekonstruksi':<12} | {'Jml Piksel':<10} | {'Rentang Level Lama'}")
        print("  " + "-" * 72)
        for row in tabel:
            lvl = row["nilai_lama"]
            rentang = f"{lvl[0]}" if len(lvl) == 1 else f"{lvl[0]}..{lvl[-1]} ({len(lvl)} lvl)"
            print(f"  {row['kelompok']:<9} | {row['nilai_baru']:<10} | {row['nilai_rekonstruksi']:<12} | "
                  f"{row['jumlah_piksel']:<10} | {rentang}")


def run(original_img):
    mode_sekarang = "Grayscale (L)" if original_img.mode == "L" else "RGB (3 Kanal)"
    mode_lawan = "RGB (3 Kanal)" if original_img.mode == "L" else "Grayscale (L)"

    print("\n--- PILIHAN MODE WARNA INPUT ---")
    print(f"Mode citra saat ini: {mode_sekarang}")
    print(f"[1] Pertahankan mode saat ini ({mode_sekarang})")
    print(f"[2] Ubah ke mode berlawanan ({mode_lawan})")
    mode_choice = prompt_int("Pilih perlakuan mode warna: ", 1, 2)

    if mode_choice == 2:
        working_img = convert_color(original_img, method="luminance")
        print(f"Citra dikonversi menjadi {mode_lawan} ({working_img.lebar}x{working_img.tinggi}).")
    else:
        working_img = original_img

    print("\n--- PEMAMPATAN CITRA (IMAGE COMPRESSION) ---")
    print("[1] Statistical Compression — Metode Huffman (Lossless)")
    print("[2] Spatial Compression — Run-Length Encoding / RLE (Lossless)")
    print("[3] Kombinasi RLE + Huffman (Lossless)")
    print("[4] Quantizing Compression — Reduksi Derajat Keabuan (Lossy)")
    choice = prompt_int("Pilih sub-operasi pemampatan: ", 1, 4)

    nama_metode = {1: "huffman", 2: "rle", 3: "rle_huffman", 4: "kuantisasi"}[choice]
    mode_tag = "gray" if working_img.mode == "L" else "rgb"
    output_dir = os.path.join(PROJECT_DIR, "output", "op_kompresi", f"{nama_metode}_{mode_tag}")
    os.makedirs(output_dir, exist_ok=True)

    bmp_awal_path = os.path.join(output_dir, "awal.bmp")
    bin_path = os.path.join(output_dir, "terkompresi.bin")
    bmp_hasil_path = os.path.join(output_dir, "hasil.bmp")

    # 1. Encode citra input menjadi format .bmp mentah (dapat dilihat langsung)
    simpan_pil(working_img, bmp_awal_path)
    citra_bmp_awal = load_image(bmp_awal_path)

    # 2. Kompresi citra dari .bmp menjadi bitstream/data terkompresi
    if choice == 1:
        hasil = kompresi_huffman(citra_bmp_awal)
        _cetak_ringkasan(hasil)
        tanya = input("Tampilkan sampel tabel kode Huffman? (y/N): ").strip().lower()
        if tanya == "y":
            _cetak_sampel_huffman(hasil["detail_kanal"])
        label = f"Huffman Lossless (Rasio {hasil['rasio']:.1f}%)"

    elif choice == 2:
        hasil = kompresi_rle(citra_bmp_awal)
        _cetak_ringkasan(hasil)
        print(f"  Elemen Awal : {hasil['jumlah_nilai_asli']:,} | Elemen RLE : {hasil['jumlah_nilai_rle']:,} "
              f"(Rasio Elemen: {hasil['rasio_nilai']:.2f}%)")
        tanya = input("Tampilkan sampel pasangan run-length? (y/N): ").strip().lower()
        if tanya == "y":
            _cetak_sampel_rle(hasil["pasangan_kanal"])
        label = f"RLE Lossless (Rasio {hasil['rasio']:.1f}%)"

    elif choice == 3:
        hasil = kompresi_rle_huffman(citra_bmp_awal)
        _cetak_ringkasan(hasil)
        print(f"  Jumlah Elemen RLE (sebelum Huffman) : {hasil['jumlah_nilai_rle']:,}")
        tanya = input("Tampilkan sampel tabel kode Huffman (hasil RLE)? (y/N): ").strip().lower()
        if tanya == "y":
            _cetak_sampel_huffman([d["huffman"] for d in hasil["detail_kanal"]])
        label = f"RLE + Huffman (Rasio {hasil['rasio']:.1f}%)"

    else:
        n_level = prompt_int("Masukkan jumlah kelompok/level keabuan baru (2-256, misal 4 atau 16): ", 2, 256)
        hasil = kompresi_kuantisasi(citra_bmp_awal, jumlah_kelompok=n_level)
        _cetak_ringkasan(hasil)
        print(f"  Representasi Baru : {hasil['bit_baru']} bit/piksel ({n_level} level)")
        tanya = input("Tampilkan tabel pengelompokan kuantisasi? (y/N): ").strip().lower()
        if tanya == "y":
            _cetak_tabel_kuantisasi(hasil["tabel_kanal"])
        label = f"Kuantisasi {n_level} Level (PSNR {hasil['psnr']:.2f} dB)"

    # 3. Simpan hasil kompresi ke .bin, lalu decode dari .bin kembali menjadi .bmp
    simpan_ke_bin(hasil, bin_path)
    citra_decoded = muat_dari_bin(bin_path)
    simpan_pil(citra_decoded, bmp_hasil_path)
    citra_bmp_hasil = load_image(bmp_hasil_path)

    size_bmp_awal = os.path.getsize(bmp_awal_path)
    size_bin = os.path.getsize(bin_path)
    size_bmp_hasil = os.path.getsize(bmp_hasil_path)
    rasio_file = hitung_rasio_kompresi(size_bmp_awal, size_bin)

    print("\n--- PIPELINE BERBASIS FILE (.bmp -> .bin -> .bmp) ---")
    print(f"  [1] BMP Awal   : {bmp_awal_path} ({size_bmp_awal:,} byte)")
    print(f"  [2] File .bin  : {bin_path} ({size_bin:,} byte, efisiensi file {rasio_file:.2f}%)")
    print(f"  [3] BMP Hasil  : {bmp_hasil_path} ({size_bmp_hasil:,} byte)")

    display_comparison(citra_bmp_awal, citra_bmp_hasil, label)


if __name__ == "__main__":
    run_standalone(run)
