import heapq
import math
import os
import sys
import matplotlib.pyplot as plt
from PIL import Image

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJECT_DIR, "img")
OUTPUT_DIR = os.path.join(PROJECT_DIR, "output")


# ===========================================================================
# Struktur Data Citra & Fungsi Bantu (dari utils.py)
# ===========================================================================

class Citra:
    """
    Representasi citra sebagai daftar kanal 2D.
      lebar  (int) : lebar citra (jumlah kolom)
      tinggi (int) : tinggi citra (jumlah baris)
      mode   (str) : "L" untuk grayscale, "RGB" untuk warna
      kanal  (list): list[kanal_idx][baris][kolom] = nilai int 0-255
    """
    __slots__ = ("lebar", "tinggi", "mode", "kanal")

    def __init__(self, lebar, tinggi, mode, kanal):
        self.lebar = lebar
        self.tinggi = tinggi
        self.mode = mode
        self.kanal = kanal


def buat_kosong(lebar, tinggi, mode, nilai=0):
    """Buat Citra kosong; semua piksel diisi dengan nilai (default 0)."""
    n = 1 if mode == "L" else 3
    kanal = [[[nilai] * lebar for _ in range(tinggi)] for _ in range(n)]
    return Citra(lebar, tinggi, mode, kanal)


def klem(nilai):
    """Batasi nilai integer ke rentang [0, 255]."""
    if nilai < 0:
        return 0
    if nilai > 255:
        return 255
    return nilai


def ke_pil(citra):
    """Konversi Citra ke objek PIL.Image."""
    img = Image.new(citra.mode, (citra.lebar, citra.tinggi))
    if citra.mode == "L":
        for y in range(citra.tinggi):
            row = citra.kanal[0][y]
            for x in range(citra.lebar):
                img.putpixel((x, y), row[x])
    else:
        r_k, g_k, b_k = citra.kanal[0], citra.kanal[1], citra.kanal[2]
        for y in range(citra.tinggi):
            r_row, g_row, b_row = r_k[y], g_k[y], b_k[y]
            for x in range(citra.lebar):
                img.putpixel((x, y), (r_row[x], g_row[x], b_row[x]))
    return img


def dari_pil(gambar):
    """Konversi PIL.Image ke Citra."""
    lebar, tinggi = gambar.size
    mode = gambar.mode

    if mode == "L":
        kanal = [[[0] * lebar for _ in range(tinggi)]]
        for y in range(tinggi):
            row = kanal[0][y]
            for x in range(lebar):
                row[x] = gambar.getpixel((x, y))
    else:
        kanal = [[[0] * lebar for _ in range(tinggi)] for _ in range(3)]
        r_k, g_k, b_k = kanal[0], kanal[1], kanal[2]
        for y in range(tinggi):
            r_row, g_row, b_row = r_k[y], g_k[y], b_k[y]
            for x in range(lebar):
                p = gambar.getpixel((x, y))
                r_row[x] = p[0]
                g_row[x] = p[1]
                b_row[x] = p[2]

    return Citra(lebar, tinggi, mode, kanal)


def get_available_images():
    """Mengembalikan daftar nama file gambar yang tersedia di folder IMG_DIR."""
    if not os.path.exists(IMG_DIR):
        os.makedirs(IMG_DIR)
        return []
    valid_exts = (".bmp", ".png", ".jpg", ".jpeg", ".webp", ".tiff")
    return [f for f in os.listdir(IMG_DIR) if f.lower().endswith(valid_exts)]


def load_image(filepath, mode=None):
    """Memuat gambar dari path dan mengembalikannya sebagai Citra."""
    img = Image.open(filepath)
    if mode is not None:
        if img.mode != mode:
            img = img.convert(mode)
    elif img.mode not in ("L", "RGB"):
        img = img.convert("RGB")
    return dari_pil(img)


def compute_histogram(citra):
    """Menghitung histogram Citra secara manual (256 bin per kanal)."""
    if citra.mode == "L":
        hist = [0] * 256
        for y in range(citra.tinggi):
            for x in range(citra.lebar):
                hist[citra.kanal[0][y][x]] += 1
        return {"gray": hist}
    else:
        hr, hg, hb = [0] * 256, [0] * 256, [0] * 256
        r_k, g_k, b_k = citra.kanal[0], citra.kanal[1], citra.kanal[2]
        for y in range(citra.tinggi):
            r_row, g_row, b_row = r_k[y], g_k[y], b_k[y]
            for x in range(citra.lebar):
                hr[r_row[x]] += 1
                hg[g_row[x]] += 1
                hb[b_row[x]] += 1
        return {"r": hr, "g": hg, "b": hb}


def are_histograms_identical(hist1, hist2):
    """Mengecek apakah dua histogram identik."""
    if set(hist1.keys()) != set(hist2.keys()):
        return False
    for k in hist1:
        if hist1[k] != hist2[k]:
            return False
    return True


def _buat_figur_perbandingan(citra_asli, citra_hasil, judul_operasi):
    """Membuat figur matplotlib 2x2: citra asli, citra hasil, dan histogram keduanya."""
    hist_orig = compute_histogram(citra_asli)
    hist_trans = compute_histogram(citra_hasil)
    identical = are_histograms_identical(hist_orig, hist_trans)

    pil_asli = ke_pil(citra_asli)
    pil_hasil = ke_pil(citra_hasil)

    fig, axes = plt.subplots(2, 2, figsize=(10, 8))

    cmap_a = "gray" if citra_asli.mode == "L" else None
    cmap_h = "gray" if citra_hasil.mode == "L" else None
    axes[0, 0].imshow(pil_asli, cmap=cmap_a, vmin=0, vmax=255)
    axes[0, 0].set_title("Citra Asli" if citra_asli.mode == "RGB" else "Citra Asli (Grayscale L)")
    axes[0, 0].axis("off")

    axes[0, 1].imshow(pil_hasil, cmap=cmap_h, vmin=0, vmax=255)
    axes[0, 1].set_title(f"Hasil: {judul_operasi}")
    axes[0, 1].axis("off")

    def _plot_hist(ax, hist, judul):
        if "gray" in hist:
            ax.plot(hist["gray"], color="black", label="Grayscale")
        else:
            ax.plot(hist["r"], color="red", label="Red")
            ax.plot(hist["g"], color="green", label="Green")
            ax.plot(hist["b"], color="blue", label="Blue")
        ax.set_title(judul)
        ax.set_xlim([0, 255])
        ax.legend()
        ax.grid(True, linestyle=":", alpha=0.6)

    _plot_hist(axes[1, 0], hist_orig, "Histogram Citra Masukan")
    status = "IDENTIK (Citra Sama)" if identical else "TIDAK IDENTIK"
    _plot_hist(axes[1, 1], hist_trans, f"Histogram Hasil [{status}]")

    plt.tight_layout()
    return fig, identical


def display_comparison(citra_asli, citra_hasil, judul_operasi):
    """Menampilkan grid 2x2 ke layar."""
    _buat_figur_perbandingan(citra_asli, citra_hasil, judul_operasi)
    plt.show()


def simpan_perbandingan(citra_asli, citra_hasil, judul_operasi, out_path):
    """Menyimpan grid 2x2 perbandingan ke file gambar."""
    fig, identical = _buat_figur_perbandingan(citra_asli, citra_hasil, judul_operasi)
    plt.savefig(out_path, dpi=150)
    plt.close(fig)
    return identical


def prompt_int(message, min_val=None, max_val=None):
    """Meminta input integer dari user dengan validasi rentang."""
    while True:
        try:
            val = int(input(message))
            if min_val is not None and val < min_val:
                raise ValueError
            if max_val is not None and val > max_val:
                raise ValueError
            return val
        except ValueError:
            print("Input tidak valid, coba lagi.")


def run_standalone(operation, mode=None):
    """Pilih citra dari IMG_DIR, lalu jalankan operasi."""
    images = get_available_images()
    if not images:
        print(f"Folder '{IMG_DIR}' kosong atau tidak berisi citra yang didukung.")
        return
    print("=== DAFTAR GAMBAR TERSEDIA ===")
    for index, name in enumerate(images, 1):
        print(f"[{index}] {name}")
    choice = prompt_int("Pilih nomor gambar (0 untuk batal): ", 0, len(images))
    if choice == 0:
        print("Operasi dibatalkan.")
        return
    path = os.path.join(IMG_DIR, images[choice - 1])
    citra = load_image(path, mode=mode)
    saluran = "Grayscale" if citra.mode == "L" else "RGB"
    print(f"\nMemuat: {path} | Resolusi: {citra.lebar}x{citra.tinggi} | Saluran: {saluran}")
    operation(citra)


# ===========================================================================
# Konversi Mode Warna (dari op_titik.py)
# ===========================================================================

def convert_color(citra, method="luminance"):
    """Konversi RGB <-> Grayscale (L)."""
    if citra.mode == "RGB":
        metode = method.strip().lower()
        use_average = metode in ("average", "mean", "rata-rata", "rata_rata")
        if not use_average and metode not in ("luminance", "ntsc"):
            raise ValueError(f"Metode konversi grayscale tidak dikenal: {method}")

        hasil = buat_kosong(citra.lebar, citra.tinggi, "L")
        k_dst = hasil.kanal[0]
        r_k, g_k, b_k = citra.kanal[0], citra.kanal[1], citra.kanal[2]
        for y in range(citra.tinggi):
            r_row, g_row, b_row = r_k[y], g_k[y], b_k[y]
            dst_row = k_dst[y]
            if use_average:
                for x in range(citra.lebar):
                    dst_row[x] = int((r_row[x] + g_row[x] + b_row[x]) / 3.0)
            else:
                for x in range(citra.lebar):
                    val = 0.299 * r_row[x] + 0.587 * g_row[x] + 0.114 * b_row[x]
                    if val < 0.0:
                        val = 0.0
                    elif val > 255.0:
                        val = 255.0
                    dst_row[x] = int(val)
        return hasil
    else:
        hasil = buat_kosong(citra.lebar, citra.tinggi, "RGB")
        k_src = citra.kanal[0]
        for y in range(citra.tinggi):
            src_row = k_src[y]
            for c in range(3):
                dst_row = hasil.kanal[c][y]
                for x in range(citra.lebar):
                    dst_row[x] = src_row[x]
        return hasil


# ===========================================================================
# Pemampatan Citra (dari op_kompresi.py)
# ===========================================================================

def hitung_rms(citra_asli, citra_kompresi):
    """Hitung Root Mean Square (RMS) error antara citra asli dan hasil dekompresi."""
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
    """Hitung Peak Signal-to-Noise Ratio (PSNR) dalam desibel (dB)."""
    rms = hitung_rms(citra_asli, citra_kompresi)
    if rms == 0.0:
        return float("inf")
    return 20.0 * math.log10(sinyal_maks / rms)


def hitung_rasio_kompresi(ukuran_asli, ukuran_kompresi):
    """Hitung rasio kompresi (%): 100% - (ukuran_kompresi / ukuran_asli * 100%)."""
    if ukuran_asli <= 0:
        return 0.0
    return 100.0 - (ukuran_kompresi / ukuran_asli * 100.0)


def _ratakan_kanal(kanal_2d):
    """Ubah matriks 2D [y][x] menjadi list 1D row-major."""
    return [nilai for baris in kanal_2d for nilai in baris]


def _bentuk_kanal(data_1d, lebar, tinggi):
    """Ubah list 1D row-major menjadi matriks 2D [y][x]."""
    return [list(data_1d[y * lebar:(y + 1) * lebar]) for y in range(tinggi)]


# --- 1. Huffman (Lossless) ---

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
    """Bangun pohon biner Huffman dari dict {simbol: frekuensi}."""
    if not frekuensi_map:
        return None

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
    """Telusuri pohon biner Huffman (kiri='0', kanan='1') -> dict {simbol: kode}."""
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
    """Kompresi urutan simbol 1D menggunakan metode Huffman."""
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
    """Kompresi citra (L atau RGB) dengan metode Huffman per kanal."""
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


# --- 2. Run-Length Encoding / RLE (Lossless) ---

def rle_encode_data(data, max_run=None):
    """Encode urutan nilai 1D menjadi daftar pasangan (nilai, run_length)."""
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
    """Kompresi citra (L atau RGB) dengan metode RLE per kanal."""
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


# --- 3. Kombinasi RLE + Huffman (Lossless) ---

def kompresi_rle_huffman(citra, bit_per_piksel=8):
    """Kompresi gabungan: lakukan RLE terlebih dahulu, lalu hasilnya di-Huffman."""
    kanal_dekompresi = []
    detail_kanal = []
    total_nilai_rle = 0
    total_bit_kompresi = 0

    for c in range(len(citra.kanal)):
        data_1d = _ratakan_kanal(citra.kanal[c])
        pasangan_rle = rle_encode_data(data_1d)
        barisan_rle = rle_ke_barisan(pasangan_rle)
        enc_huff = huffman_encode_data(barisan_rle)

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


# --- 4. Quantizing Compression (Lossy) ---

def _kelompokkan_histogram(frek_terurut, jumlah_kelompok):
    """Kelompokkan level keabuan terurut menjadi `jumlah_kelompok` grup."""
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


def _kuantisasi_kanal(kanal_2d, jumlah_kelompok):
    """Terapkan quantizing compression pada satu kanal 2D."""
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
    """Kompresi citra lossy dengan Quantizing Compression."""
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


# ===========================================================================
# Utilitas Cetak Laporan Terminal & Generator Markdown Huffman
# ===========================================================================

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


def format_tree(node, max_depth=None):
    """Susun representasi teks pohon biner Huffman."""
    lines = []

    def _walk(curr, prefix, is_last, edge_label, depth):
        if curr is None:
            return
        connector = "" if depth == 0 else ("└── " if is_last else "├── ")
        label_prefix = f"[{edge_label}] " if edge_label is not None else ""
        if curr.kiri is None and curr.kanan is None:
            desc = f"Daun(simbol={curr.simbol}, frek={curr.frekuensi:,})"
        else:
            desc = f"Node(frek={curr.frekuensi:,})"

        if max_depth is not None and depth == max_depth and (curr.kiri is not None or curr.kanan is not None):
            desc += " ..."

        lines.append(f"{prefix}{connector}{label_prefix}{desc}")

        if max_depth is not None and depth >= max_depth:
            return

        child_prefix = prefix + ("" if depth == 0 else ("    " if is_last else "│   "))
        children = []
        if curr.kiri is not None:
            children.append(("0", curr.kiri))
        if curr.kanan is not None:
            children.append(("1", curr.kanan))
        for idx, (lbl, ch) in enumerate(children):
            _walk(ch, child_prefix, idx == len(children) - 1, lbl, depth + 1)

    _walk(node, "", True, None, 0)
    return "\n".join(lines)


def _build_section_md(judul_bagian, working_img, hasil, img_filename, identical):
    psnr_str = "tak hingga (Lossless Sempurna)" if math.isinf(hasil["psnr"]) else f"{hasil['psnr']:.2f} dB"
    byte_asli = hasil["bit_asli"] / 8.0
    byte_komp = hasil["bit_kompresi"] / 8.0
    label = f"Huffman Lossless (Rasio {hasil['rasio']:.2f}%)"

    nama_kanal = ["Kanal 0 (Red)", "Kanal 1 (Green)", "Kanal 2 (Blue)"] if len(hasil["detail_kanal"]) == 3 else ["Grayscale (L)"]

    md = []
    md.append(f"## {judul_bagian}")
    md.append("")
    md.append(f"### HASIL PEMAMPATAN: {hasil['metode']} — Mode `{working_img.mode}`")
    md.append("")
    md.append("| Parameter | Nilai |")
    md.append("| :--- | :--- |")
    md.append(f"| Metode | {hasil['metode']} |")
    md.append(f"| Mode Warna Masukan | `{working_img.mode}` ({len(working_img.kanal)} kanal) |")
    md.append(f"| Ukuran Asli | {hasil['bit_asli']:,} bit ({byte_asli:,.2f} byte) |")
    md.append(f"| Ukuran Kompresi | {hasil['bit_kompresi']:,} bit ({byte_komp:,.2f} byte) |")
    md.append(f"| Rasio Kompresi | {hasil['rasio']:.2f}% |")
    md.append(f"| RMS Error | {hasil['rms']:.4f} |")
    md.append(f"| PSNR | {psnr_str} |")
    md.append("")

    if len(hasil["detail_kanal"]) > 1:
        md.append("#### Ringkasan Per Kanal")
        md.append("")
        md.append("| Kanal | Simbol Unik | Bit Asli | Bit Kompresi | Rasio Kanal | Panjang Kode (Min–Maks) |")
        md.append("| :--- | ---: | ---: | ---: | ---: | :---: |")
        bit_asli_kanal = working_img.lebar * working_img.tinggi * 8
        for idx, enc in enumerate(hasil["detail_kanal"]):
            bit_k = len(enc["bitstream"])
            rasio_k = 100.0 - (bit_k / bit_asli_kanal * 100.0)
            lengths = [len(k) for k in enc["tabel_kode"].values()]
            md.append(
                f"| {nama_kanal[idx]} | {len(enc['tabel_kode'])} | {bit_asli_kanal:,} | {bit_k:,} | {rasio_k:.2f}% | {min(lengths)}–{max(lengths)} bit |"
            )
        md.append("")

    md.append("### Tree Biner Huffman")
    md.append("")
    for idx, enc in enumerate(hasil["detail_kanal"]):
        md.append(f"#### {nama_kanal[idx]}")
        md.append("")
        md.append("Ringkasan 4 level teratas dari akar:")
        md.append("")
        md.append("```text")
        md.append(format_tree(enc["pohon"], max_depth=3))
        md.append("```")
        md.append("")
        md.append("<details>")
        md.append(f"<summary>Tree Biner Lengkap {nama_kanal[idx]} ({len(enc['tabel_kode'])} daun)</summary>")
        md.append("")
        md.append("```text")
        md.append(format_tree(enc["pohon"], max_depth=None))
        md.append("```")
        md.append("")
        md.append("</details>")
        md.append("")

    md.append("### Tabel Kode Huffman")
    md.append("")
    for idx, enc in enumerate(hasil["detail_kanal"]):
        tabel = enc["tabel_kode"]
        frek = enc["frekuensi"]
        item_urut = sorted(tabel.items(), key=lambda kv: (-frek[kv[0]], kv[0]))

        md.append(f"#### {nama_kanal[idx]} ({len(item_urut)} simbol unik)")
        md.append("")
        md.append("15 simbol dengan frekuensi tertinggi:")
        md.append("")
        md.append("| Simbol | Frekuensi | Panjang | Kode Huffman |")
        md.append("| :---: | ---: | :---: | :--- |")
        for simbol, kode in item_urut[:15]:
            md.append(f"| {simbol} | {frek[simbol]:,} | {len(kode)} | `{kode}` |")
        md.append("")

        md.append("<details>")
        md.append(f"<summary>Tabel Kode Lengkap {nama_kanal[idx]} ({len(item_urut)} simbol)</summary>")
        md.append("")
        md.append("| Simbol | Frekuensi | Panjang | Kode Huffman |")
        md.append("| :---: | ---: | :---: | :--- |")
        for simbol, kode in item_urut:
            md.append(f"| {simbol} | {frek[simbol]:,} | {len(kode)} | `{kode}` |")
        md.append("")
        md.append("</details>")
        md.append("")

    status_hist = "IDENTIK (Citra Sama)" if identical else "TIDAK IDENTIK"
    md.append(f"### Perbandingan Citra Asli dengan Hasil: {label}")
    md.append("")
    md.append(f"- **Status Histogram**: `{status_hist}`")
    md.append(f"- **File Gambar**: `output/{img_filename}`")
    md.append("")
    md.append(f"![Perbandingan {working_img.mode} Huffman Lossless]({img_filename})")
    md.append("")
    return md


def generate_laporan_huffman(nama_file="Tantangan.jpg"):
    """Jalankan kompresi Huffman RGB & Grayscale, simpan PNG perbandingan dan laporan Markdown ke output/."""
    input_path = os.path.join(IMG_DIR, nama_file)
    if not os.path.exists(input_path):
        print(f"File citra tidak ditemukan: {input_path}")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    stem = os.path.splitext(nama_file)[0].lower()

    citra_rgb = load_image(input_path, mode="RGB")
    hasil_rgb = kompresi_huffman(citra_rgb)
    img_rgb_name = f"perbandingan_huffman_{stem}.png"
    ident_rgb = simpan_perbandingan(
        citra_rgb,
        hasil_rgb["citra_hasil"],
        f"Huffman Lossless (Rasio {hasil_rgb['rasio']:.2f}%)",
        os.path.join(OUTPUT_DIR, img_rgb_name),
    )

    citra_gray = convert_color(citra_rgb, method="luminance")
    hasil_gray = kompresi_huffman(citra_gray)
    img_gray_name = f"perbandingan_huffman_{stem}_grayscale.png"
    ident_gray = simpan_perbandingan(
        citra_gray,
        hasil_gray["citra_hasil"],
        f"Huffman Lossless (Rasio {hasil_gray['rasio']:.2f}%)",
        os.path.join(OUTPUT_DIR, img_gray_name),
    )

    md = []
    md.append("# Pemampatan Citra — Statistical Compression (Huffman Lossless)")
    md.append("")
    md.append(f"- **Citra Masukan**: `img/{nama_file}` ({citra_rgb.lebar} × {citra_rgb.tinggi} piksel, mode asli `{citra_rgb.mode}`)")
    md.append("- **Program**: `Demo UAS.py` (self-standing)")
    md.append("- **Opsi Mode Warna**:")
    md.append("  1. `[1]` Pertahankan mode asli (`RGB`, 3 kanal)")
    md.append("  2. `[2]` Ubah ke mode berlawanan (`Grayscale (L)`, 1 kanal via `convert_color(..., method=\"luminance\")`)")
    md.append("")
    md.append("## Ringkasan Perbandingan Mode RGB vs Grayscale (L)")
    md.append("")
    md.append("| Aspek | Opsi [1]: RGB (3 Kanal) | Opsi [2]: Grayscale (L) |")
    md.append("| :--- | ---: | ---: |")
    md.append(f"| Ukuran Asli | {hasil_rgb['bit_asli']:,} bit ({hasil_rgb['bit_asli']/8:,.2f} byte) | {hasil_gray['bit_asli']:,} bit ({hasil_gray['bit_asli']/8:,.2f} byte) |")
    md.append(f"| Ukuran Kompresi | {hasil_rgb['bit_kompresi']:,} bit ({hasil_rgb['bit_kompresi']/8:,.2f} byte) | {hasil_gray['bit_kompresi']:,} bit ({hasil_gray['bit_kompresi']/8:,.2f} byte) |")
    md.append(f"| Rasio Kompresi | {hasil_rgb['rasio']:.2f}% | {hasil_gray['rasio']:.2f}% |")
    md.append(f"| RMS Error | {hasil_rgb['rms']:.4f} | {hasil_gray['rms']:.4f} |")
    md.append("| PSNR | tak hingga (Lossless Sempurna) | tak hingga (Lossless Sempurna) |")
    md.append(f"| Status Histogram | `{'IDENTIK (Citra Sama)' if ident_rgb else 'TIDAK IDENTIK'}` | `{'IDENTIK (Citra Sama)' if ident_gray else 'TIDAK IDENTIK'}` |")
    md.append("")
    md.append("---")
    md.append("")
    md.extend(_build_section_md("1. Opsi [1] — Mode Asli `RGB` (3 Kanal)", citra_rgb, hasil_rgb, img_rgb_name, ident_rgb))
    md.append("---")
    md.append("")
    md.extend(_build_section_md("2. Opsi [2] — Konversi ke `Grayscale (L)` (Luminance)", citra_gray, hasil_gray, img_gray_name, ident_gray))

    md_path = os.path.join(OUTPUT_DIR, f"hasil_huffman_{stem}.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    _cetak_ringkasan(hasil_rgb)
    _cetak_ringkasan(hasil_gray)
    print(f"\nLaporan Markdown  -> {md_path}")
    print(f"Gambar RGB        -> {os.path.join(OUTPUT_DIR, img_rgb_name)}")
    print(f"Gambar Grayscale  -> {os.path.join(OUTPUT_DIR, img_gray_name)}")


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

    if choice == 1:
        hasil = kompresi_huffman(working_img)
        _cetak_ringkasan(hasil)
        tanya = input("Tampilkan sampel tabel kode Huffman? (y/N): ").strip().lower()
        if tanya == "y":
            _cetak_sampel_huffman(hasil["detail_kanal"])
        label = f"Huffman Lossless (Rasio {hasil['rasio']:.1f}%)"

    elif choice == 2:
        hasil = kompresi_rle(working_img)
        _cetak_ringkasan(hasil)
        print(f"  Elemen Awal : {hasil['jumlah_nilai_asli']:,} | Elemen RLE : {hasil['jumlah_nilai_rle']:,} "
              f"(Rasio Elemen: {hasil['rasio_nilai']:.2f}%)")
        tanya = input("Tampilkan sampel pasangan run-length? (y/N): ").strip().lower()
        if tanya == "y":
            _cetak_sampel_rle(hasil["pasangan_kanal"])
        label = f"RLE Lossless (Rasio {hasil['rasio']:.1f}%)"

    elif choice == 3:
        hasil = kompresi_rle_huffman(working_img)
        _cetak_ringkasan(hasil)
        print(f"  Jumlah Elemen RLE (sebelum Huffman) : {hasil['jumlah_nilai_rle']:,}")
        tanya = input("Tampilkan sampel tabel kode Huffman (hasil RLE)? (y/N): ").strip().lower()
        if tanya == "y":
            _cetak_sampel_huffman([d["huffman"] for d in hasil["detail_kanal"]])
        label = f"RLE + Huffman (Rasio {hasil['rasio']:.1f}%)"

    else:
        n_level = prompt_int("Masukkan jumlah kelompok/level keabuan baru (2-256, misal 4 atau 16): ", 2, 256)
        hasil = kompresi_kuantisasi(working_img, jumlah_kelompok=n_level)
        _cetak_ringkasan(hasil)
        print(f"  Representasi Baru : {hasil['bit_baru']} bit/piksel ({n_level} level)")
        tanya = input("Tampilkan tabel pengelompokan kuantisasi? (y/N): ").strip().lower()
        if tanya == "y":
            _cetak_tabel_kuantisasi(hasil["tabel_kanal"])
        label = f"Kuantisasi {n_level} Level (PSNR {hasil['psnr']:.2f} dB)"

    display_comparison(working_img, hasil["citra_hasil"], label)


def main():
    if "--auto" in sys.argv:
        generate_laporan_huffman("Tantangan.jpg")
        return

    print("=== DEMO UAS: PEMAMPATAN CITRA (SELF-STANDING) ===")
    print("[1] Buat Laporan Huffman img/Tantangan.jpg (RGB & Grayscale) ke output/")
    print("[2] Jalankan Mode Interaktif Pemampatan Citra (pilih gambar & metode)")
    mode = prompt_int("Pilih mode eksekusi (1/2): ", 1, 2)

    if mode == 1:
        generate_laporan_huffman("Tantangan.jpg")
    else:
        run_standalone(run)


if __name__ == "__main__":
    main()
