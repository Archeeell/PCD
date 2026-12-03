"""
Kombinasi RLE + Metode Huffman (Lossless) — Pemampatan Citra.

Alur kerja materi Pengolahan Citra (Idhawati Hestiningsih):
    1. Lakukan kompresi Run-Length Encoding (RLE) pada citra -> hasilkan barisan datar
       [nilai_1, panjang_1, nilai_2, panjang_2, ...].
    2. Hasil barisan RLE dimampatkan kembali menggunakan metode Huffman untuk
       memperoleh rasio kompresi lebih tinggi.
    3. Dekompresi dilakukan terbalik: Huffman decode -> RLE decode -> matriks 2D.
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


def _rle_encode_barisan(data):
    """Encode barisan 1D menjadi barisan datar [nilai, run_length, ...]."""
    if not data:
        return []
    barisan = []
    aktif = data[0]
    panjang = 1
    for v in data[1:]:
        if v == aktif:
            panjang += 1
        else:
            barisan.append(aktif)
            barisan.append(panjang)
            aktif = v
            panjang = 1
    barisan.append(aktif)
    barisan.append(panjang)
    return barisan


def _rle_decode_barisan(barisan):
    """Decode barisan datar [nilai, run_length, ...] menjadi data piksel 1D."""
    hasil = []
    for i in range(0, len(barisan), 2):
        hasil.extend([barisan[i]] * barisan[i + 1])
    return hasil


def _huffman_encode(data):
    """Bangun pohon & tabel kode Huffman lalu encode list 1D ke bitstream."""
    if not data:
        return "", {}, None, 0
    frek = {}
    for s in data:
        frek[s] = frek.get(s, 0) + 1

    heap = []
    urutan = 0
    for simbol, f in sorted(frek.items(), key=lambda kv: (kv[1], kv[0])):
        heapq.heappush(heap, (f, urutan, _SimpulHuffman(simbol, f)))
        urutan += 1

    while len(heap) > 1:
        f_l, _, kiri = heapq.heappop(heap)
        f_r, _, kanan = heapq.heappop(heap)
        gabung = _SimpulHuffman(None, f_l + f_r, kiri=kiri, kanan=kanan)
        heapq.heappush(heap, (gabung.frekuensi, urutan, gabung))
        urutan += 1

    akar = heap[0][2]
    tabel = {}
    if akar.kiri is None and akar.kanan is None:
        tabel[akar.simbol] = "0"
    else:
        def _telusur(s, kode):
            if s.kiri is None and s.kanan is None:
                tabel[s.simbol] = kode
                return
            if s.kiri is not None:
                _telusur(s.kiri, kode + "0")
            if s.kanan is not None:
                _telusur(s.kanan, kode + "1")
        _telusur(akar, "")

    bitstream = "".join(tabel[s] for s in data)
    return bitstream, tabel, akar, len(data)


def _huffman_decode(bitstream, akar, jumlah_simbol):
    """Decode bitstream Huffman menjadi list simbol 1D."""
    if akar is None or jumlah_simbol == 0:
        return []
    if akar.kiri is None and akar.kanan is None:
        return [akar.simbol] * jumlah_simbol

    hasil = []
    curr = akar
    for bit in bitstream:
        curr = curr.kiri if bit == "0" else curr.kanan
        if curr.kiri is None and curr.kanan is None:
            hasil.append(curr.simbol)
            curr = akar
            if len(hasil) == jumlah_simbol:
                break
    return hasil


def kompresi_rle_huffman(matriks, bit_per_piksel=8):
    """Kompresi gabungan RLE diikuti Huffman pada matriks grayscale 2D."""
    if not matriks or not matriks[0]:
        return {
            "metode": "Kombinasi RLE + Huffman (Lossless)",
            "citra_hasil": [],
            "jumlah_nilai_rle": 0,
            "bit_asli": 0,
            "bit_kompresi": 0,
            "rasio": 0.0,
            "rms": 0.0,
            "psnr": float("inf"),
        }

    tinggi = len(matriks)
    lebar = len(matriks[0])
    data_1d = [v for baris in matriks for v in baris]

    # Langkah 1: RLE
    barisan_rle = _rle_encode_barisan(data_1d)
    # Langkah 2: Huffman pada barisan RLE
    bitstream, tabel, akar, jml_simbol = _huffman_encode(barisan_rle)

    # Langkah 3: Dekompresi berantai (Huffman decode -> RLE decode)
    dec_barisan = _huffman_decode(bitstream, akar, jml_simbol)
    dec_1d = _rle_decode_barisan(dec_barisan)
    citra_hasil = [dec_1d[y * lebar:(y + 1) * lebar] for y in range(tinggi)]

    bit_asli = tinggi * lebar * bit_per_piksel
    bit_kompresi = len(bitstream)

    return {
        "metode": "Kombinasi RLE + Huffman (Lossless)",
        "citra_hasil": citra_hasil,
        "barisan_rle": barisan_rle,
        "tabel_kode": tabel,
        "jumlah_nilai_rle": len(barisan_rle),
        "bit_asli": bit_asli,
        "bit_kompresi": bit_kompresi,
        "rasio": _hitung_rasio(bit_asli, bit_kompresi),
        "rms": _hitung_rms(matriks, citra_hasil),
        "psnr": _hitung_psnr(matriks, citra_hasil),
    }


if __name__ == "__main__":
    matriks_pdf = [
        [1, 2, 1, 1, 1, 1],
        [1, 3, 4, 4, 4, 4],
        [1, 1, 3, 3, 3, 5],
        [1, 1, 1, 1, 3, 3],
    ]

    print("=== DEMO KOMBINASI RLE + HUFFMAN ===")
    hasil = kompresi_rle_huffman(matriks_pdf)
    print("Barisan RLE         :", hasil["barisan_rle"])
    print(f"Bit awal (8-bit)    : {hasil['bit_asli']} bit")
    print(f"Bit RLE + Huffman   : {hasil['bit_kompresi']} bit")
    print(f"Rasio kompresi      : {hasil['rasio']:.2f}%")
    print(f"Lossless identik?   : {hasil['citra_hasil'] == matriks_pdf}")
