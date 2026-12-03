"""
Statistical Compression — Metode Huffman (Lossless) — Pemampatan Citra.

Algoritma materi Pengolahan Citra (Idhawati Hestiningsih):
    1. Hitung frekuensi kemunculan tiap derajat keabuan pada citra.
    2. Urutkan menaik berdasarkan frekuensi; tiap simbol menjadi daun pohon biner.
    3. Gabungkan 2 pohon berfrekuensi terkecil menjadi 1 akar (yang lebih kecil di sisi kiri).
    4. Ulangi langkah 2-3 sampai tersisa 1 pohon biner utuh.
    5. Beri label sisi kiri = '0' dan sisi kanan = '1', lalu telusuri dari akar ke daun.
    6. Simbol yang sering muncul mendapat kode bit pendek, simbol jarang mendapat kode panjang.

Metrik Evaluasi:
    - RMS   = sqrt( sum((f - f')^2) / (tinggi * lebar) )
    - PSNR  = 20 * log10(255 / RMS)  (tak hingga jika RMS == 0)
    - Ratio = 100% - (bit_kompresi / bit_asli * 100%)
"""

import heapq
import math


class _SimpulHuffman:
    """Simpul pohon biner Huffman."""
    __slots__ = ("simbol", "frekuensi", "kiri", "kanan")

    def __init__(self, simbol, frekuensi, kiri=None, kanan=None):
        self.simbol = simbol
        self.frekuensi = frekuensi
        self.kiri = kiri
        self.kanan = kanan


def hitung_rms(matriks_asli, matriks_hasil):
    """Menghitung Root Mean Square error antara citra asli dan hasil dekompresi."""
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


def hitung_psnr(matriks_asli, matriks_hasil, sinyal_maks=255):
    """Menghitung Peak Signal-to-Noise Ratio (dB)."""
    rms = hitung_rms(matriks_asli, matriks_hasil)
    if rms == 0.0:
        return float("inf")
    return 20.0 * math.log10(sinyal_maks / rms)


def hitung_rasio_kompresi(ukuran_asli, ukuran_kompresi):
    """Ratio = 100% - (ukuran_kompresi / ukuran_asli * 100%)."""
    if ukuran_asli <= 0:
        return 0.0
    return 100.0 - (ukuran_kompresi / ukuran_asli * 100.0)


def hitung_frekuensi(data):
    """Menghitung frekuensi tiap simbol pada list 1D."""
    frek = {}
    for simbol in data:
        frek[simbol] = frek.get(simbol, 0) + 1
    return frek


def bangun_pohon_huffman(frekuensi_map):
    """Membangun pohon biner Huffman dari dictionary {simbol: frekuensi}."""
    if not frekuensi_map:
        return None

    item_urut = sorted(frekuensi_map.items(), key=lambda kv: (kv[1], kv[0]))
    heap = []
    urutan = 0
    for simbol, frek in item_urut:
        heapq.heappush(heap, (frek, urutan, _SimpulHuffman(simbol, frek)))
        urutan += 1

    while len(heap) > 1:
        f_kiri, _, kiri = heapq.heappop(heap)
        f_kanan, _, kanan = heapq.heappop(heap)
        gabung = _SimpulHuffman(None, f_kiri + f_kanan, kiri=kiri, kanan=kanan)
        heapq.heappush(heap, (gabung.frekuensi, urutan, gabung))
        urutan += 1

    return heap[0][2]


def bangun_tabel_kode_huffman(akar):
    """Menelusuri pohon dari akar ke daun (kiri='0', kanan='1') -> {simbol: kode_bit}."""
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
    """Encode barisan simbol 1D menjadi bitstream Huffman."""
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
    """Decode bitstream Huffman kembali menjadi barisan simbol 1D."""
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


def kompresi_huffman(matriks, bit_per_piksel=8):
    """
    Kompresi & dekompresi matriks grayscale 2D dengan metode Huffman.
    Mengembalikan dict hasil evaluasi lengkap.
    """
    if not matriks or not matriks[0]:
        return {
            "metode": "Huffman (Lossless)",
            "citra_hasil": [],
            "bit_asli": 0,
            "bit_kompresi": 0,
            "rasio": 0.0,
            "rms": 0.0,
            "psnr": float("inf"),
            "detail": {},
        }

    tinggi = len(matriks)
    lebar = len(matriks[0])

    # Ratakan matriks 2D menjadi barisan 1D
    data_1d = [v for baris in matriks for v in baris]
    enc = huffman_encode_data(data_1d)
    dec_1d = huffman_decode_data(enc["bitstream"], enc["pohon"], enc["jumlah_simbol"])

    # Susun ulang ke matriks 2D
    citra_hasil = [dec_1d[y * lebar:(y + 1) * lebar] for y in range(tinggi)]

    bit_asli = tinggi * lebar * bit_per_piksel
    bit_kompresi = len(enc["bitstream"])
    rasio = hitung_rasio_kompresi(bit_asli, bit_kompresi)
    rms = hitung_rms(matriks, citra_hasil)
    psnr = hitung_psnr(matriks, citra_hasil)

    return {
        "metode": "Huffman (Lossless)",
        "citra_hasil": citra_hasil,
        "detail": enc,
        "bit_asli": bit_asli,
        "bit_kompresi": bit_kompresi,
        "rasio": rasio,
        "rms": rms,
        "psnr": psnr,
    }


if __name__ == "__main__":
    # Contoh tabel frekuensi persis dari materi PDF hlm. 35-38
    frek_pdf = {0: 790, 1: 1023, 2: 850, 3: 656, 4: 329, 5: 245, 6: 122, 7: 81}
    pohon = bangun_pohon_huffman(frek_pdf)
    tabel = bangun_tabel_kode_huffman(pohon)

    print("=== DEMO KOMPRESI HUFFMAN (PDF hlm. 35-38) ===")
    print("Derajat | Frekuensi | Kode Huffman | Panjang")
    print("-" * 46)
    total_bit = 0
    for k in sorted(frek_pdf):
        kode = tabel[k]
        total_bit += frek_pdf[k] * len(kode)
        print(f"   {k}    | {frek_pdf[k]:9d} | {kode:<12} | {len(kode)} bit")

    bit_awal = 4096 * 3
    rasio = hitung_rasio_kompresi(bit_awal, total_bit)
    print(f"\nUkuran awal (3-bit) : {bit_awal} bit")
    print(f"Ukuran kompresi     : {total_bit} bit")
    print(f"Rasio kompresi      : {rasio:.2f}%")
