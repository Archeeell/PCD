"""
tests/uji_materi.py
Uji materi kuliah Pengolahan Citra (Idhawati Hestiningsih).
Semua perhitungan mengacu pada matriks PDF hlm. 5x5.
Jalankan langsung: python tests/uji_materi.py
Tanpa numpy, tanpa pytest.
"""

import sys
import math
from pathlib import Path

# Bootstrap path agar bisa dijalankan langsung
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.op_01_titik.brightness import adjust_brightness
from src.op_01_titik.contrast import adjust_contrast
from src.op_01_titik.negasi import negate
from src.op_01_titik.konversi_grayscale import rgb_ke_grayscale, grayscale_ke_rgb
from src.op_01_titik.thresholding_tunggal import apply_threshold
from src.op_02_geometri.flipping import flip_horizontal, flip_vertical, flip_combined
from src.op_02_geometri.rotating import rotate_90_cw, rotate_180_cw, rotate_free
from src.op_02_geometri.cropping import crop_image
from src.op_02_geometri.scaling import scale_image
from src.op_03_bingkai.blending import blend_images
from src.op_03_bingkai.deteksi_gerakan import detect_motion
from src.op_03_bingkai.operasi_logika import (logic_and, logic_or, logic_xor, logic_sub, logic_not)
from src.op_04_global.histogram import hitung_histogram
from src.op_04_global.ekualisasi_histogram import histogram_equalization
from src.op_06_thresholding.threshold_histogram import histogram_analysis_threshold
from src.op_06_thresholding.threshold_otsu import otsu_threshold
from src.op_06_thresholding.threshold_adaptive_mean import adaptive_mean_threshold
from src.op_06_thresholding.threshold_adaptive_gaussian import adaptive_gaussian_threshold
from src.op_05_bertetangga.deteksi_tepi import (
    GRADIENTS, LAPLACIANS, hitung_komponen_gradien, gabung_gradien, edge_detection
)
from src.op_05_bertetangga.smoothing import smoothing
from src.op_05_bertetangga.sharpening import sharpening
from src.op_05_bertetangga.emboss import emboss_response, emboss
from src.op_05_bertetangga.noise_mean import mean_filter
from src.op_05_bertetangga.noise_median import median_filter as noise_median_filter
from src.op_05_bertetangga.noise_midpoint import midpoint_filter
from src.op_05_bertetangga.noise_gaussian import gaussian_filter
from src.op_07_ekstraksi_citra.karakteristik_dan_piksel import (
    ekstrak_karakteristik, get_pixel, set_pixel
)
from src.op_07_ekstraksi_citra.baca_header_file import ekstrak_header_file
from src.op_07_ekstraksi_citra.buat_citra_dan_bmp import (
    buat_citra_baru, simpan_bmp_manual, muat_bmp_manual
)
from src.op_08_kompresi.huffman import (
    hitung_rms, hitung_psnr, hitung_rasio_kompresi,
    bangun_pohon_huffman, bangun_tabel_kode_huffman,
    huffman_encode_data, huffman_decode_data, kompresi_huffman
)
from src.op_08_kompresi.rle import rle_encode_data, rle_decode_data, kompresi_rle
from src.op_08_kompresi.rle_huffman import kompresi_rle_huffman
from src.op_08_kompresi.kuantisasi import kompresi_kuantisasi


# ─────────────────────────────────────────────────────────────────────────────
# Matriks uji dari PDF hlm. -- 5x5 grayscale, titik (x=2, y=2) = 160
# ─────────────────────────────────────────────────────────────────────────────
DATA_5X5 = [
    [250, 240, 200, 200, 180],
    [240, 200, 180, 150, 150],
    [180, 160, 160, 150, 120],
    [180, 140, 120, 120, 100],
    [160, 130, 100,  80,  60],
]

X, Y = 2, 2  # titik uji

SQRT2 = math.sqrt(2.0)

lulus = 0
gagal = 0

def cek(nama, nilai_aktual, nilai_ekspektasi, toleransi=0):
    global lulus, gagal
    if toleransi == 0:
        ok = nilai_aktual == nilai_ekspektasi
    else:
        ok = abs(nilai_aktual - nilai_ekspektasi) <= toleransi
    if ok:
        lulus += 1
        print(f"  LULUS  {nama}: {nilai_aktual} (ekspektasi {nilai_ekspektasi})")
    else:
        gagal += 1
        print(f"  GAGAL  {nama}: {nilai_aktual} (ekspektasi {nilai_ekspektasi}, tol={toleransi})")

print("=" * 60)
print("UJI OPERASI BERTETANGGA")
print("=" * 60)

# Smoothing 5-titik -> 154
sm5 = smoothing(DATA_5X5, 5)
cek("Smoothing 5-titik (2,2)", sm5[Y][X], 154)

# Smoothing 3x3 -> 153
sm3 = smoothing(DATA_5X5, 3)
cek("Smoothing 3x3 (2,2)", sm3[Y][X], 153)

# Smoothing 5x5 -> 158
sm25 = smoothing(DATA_5X5, 25)
cek("Smoothing 5x5 (2,2)", sm25[Y][X], 158)

# Sharpening alpha=1 5-titik -> 190
sh5 = sharpening(DATA_5X5, alpha=1.0, neighborhood=5)
cek("Sharpening 5-titik alpha=1 (2,2)", sh5[Y][X], 190)

# Sharpening alpha=1 9-titik -> 220
sh9 = sharpening(DATA_5X5, alpha=1.0, neighborhood=9)
cek("Sharpening 9-titik alpha=1 (2,2)", sh9[Y][X], 220)

# Median 3x3 -> 150
med_c = noise_median_filter(DATA_5X5, 3)
cek("Median 3x3 (2,2)", med_c[Y][X], 150)

# Mean 3x3 -> 153
mean_c = mean_filter(DATA_5X5, 3)
cek("Mean 3x3 (2,2)", mean_c[Y][X], 153)

# Midpoint 3x3 -> 160
mid_c = midpoint_filter(DATA_5X5, 3)
cek("Midpoint 3x3 (2,2)", mid_c[Y][X], 160)

# Gaussian 3x3 sigma=1.0 (berada dalam rentang tetangga valid 120..200)
gauss_c = gaussian_filter(DATA_5X5, 3, 1.0)
cek("Gaussian 3x3 (2,2) pada rentang valid", 140 <= gauss_c[Y][X] <= 170, True)

# Validasi ukuran jendela tidak valid (< 3 atau genap) ditolak ValueError
for nama_fn, fn in [("Mean", mean_filter), ("Median", noise_median_filter),
                     ("Midpoint", midpoint_filter), ("Gaussian", gaussian_filter)]:
    for bad_w in (1, 4):
        try:
            fn(DATA_5X5, bad_w)
            cek(f"{nama_fn} jendela={bad_w} ditolak", False, True)
        except ValueError:
            cek(f"{nama_fn} jendela={bad_w} ditolak", True, True)

for nama_op, fn_call in [
    ("Smoothing neighborhood=4", lambda: smoothing(DATA_5X5, 4)),
    ("Sharpening neighborhood=4", lambda: sharpening(DATA_5X5, 1.0, 4)),
    ("Deteksi Tepi combo=9", lambda: edge_detection(DATA_5X5, "Sobel", 9)),
]:
    try:
        fn_call()
        cek(f"{nama_op} ditolak", False, True)
    except ValueError:
        cek(f"{nama_op} ditolak", True, True)

print("\n--- Emboss ---")
# Emboss beta=2 kiri, respons mentah di (2,2) -> 0
emb_kiri = emboss_response(DATA_5X5, beta=2, direction="Dari arah kiri")
cek("Emboss kiri raw (2,2)", round(emb_kiri[Y][X]), 0)
cek("Emboss kiri final (2,2) -> 128", emboss(DATA_5X5, beta=2, direction="Dari arah kiri")[Y][X], 128)

# Emboss beta=2 kanan atas, respons mentah di (2,2) -> 40
emb_kanan = emboss_response(DATA_5X5, beta=2, direction="Dari arah kanan atas")
cek("Emboss kanan atas raw (2,2)", round(emb_kanan[Y][X]), 40)
cek("Emboss kanan atas final (2,2) -> 168", emboss(DATA_5X5, beta=2, direction="Dari arah kanan atas")[Y][X], 168)

print("\n--- Laplacian ---")
# Laplacian 9 titik I -> 60
lap9 = edge_detection(DATA_5X5, "Laplacian 9 titik I", 4)
cek("Laplacian 9 titik I (2,2)", lap9[Y][X], 60)

print("\n--- Deteksi Tepi Roberts ---")
rob_gx_k, rob_gy_k = hitung_komponen_gradien(DATA_5X5, "Roberts")
rob_gx = round(rob_gx_k[Y][X])
rob_gy = round(rob_gy_k[Y][X])
cek("Roberts K1 (2,2)", abs(rob_gx), 40)
cek("Roberts K2 (2,2)", abs(rob_gy), 30)

cek("Roberts combo-1 jumlah (2,2)", edge_detection(DATA_5X5, "Roberts", 1)[Y][X], 70)
cek("Roberts combo-2 maksimum (2,2)", edge_detection(DATA_5X5, "Roberts", 2)[Y][X], 40)
cek("Roberts combo-3 rerata (2,2)", edge_detection(DATA_5X5, "Roberts", 3)[Y][X], 35)
cek("Roberts combo-4 magnitude (2,2)", edge_detection(DATA_5X5, "Roberts", 4)[Y][X], 50)

print("\n--- Deteksi Tepi Prewitt ---")
pre_gx_k, pre_gy_k = hitung_komponen_gradien(DATA_5X5, "Prewitt")
cek("Prewitt K1 (2,2)", abs(round(pre_gx_k[Y][X])), 80)
cek("Prewitt K2 (2,2)", abs(round(pre_gy_k[Y][X])), 150)
cek("Prewitt combo-1 jumlah", edge_detection(DATA_5X5, "Prewitt", 1)[Y][X], 230)
cek("Prewitt combo-2 maksimum", edge_detection(DATA_5X5, "Prewitt", 2)[Y][X], 150)
cek("Prewitt combo-3 rerata", edge_detection(DATA_5X5, "Prewitt", 3)[Y][X], 115)
cek("Prewitt combo-4 magnitude", edge_detection(DATA_5X5, "Prewitt", 4)[Y][X], 170)

print("\n--- Deteksi Tepi Sobel ---")
sob_gx_k, sob_gy_k = hitung_komponen_gradien(DATA_5X5, "Sobel")
cek("Sobel K1 (2,2)", abs(round(sob_gx_k[Y][X])), 90)
cek("Sobel K2 (2,2)", abs(round(sob_gy_k[Y][X])), 210)
cek("Sobel combo-1 jumlah (clamp)", edge_detection(DATA_5X5, "Sobel", 1)[Y][X], 255)
cek("Sobel combo-2 maksimum", edge_detection(DATA_5X5, "Sobel", 2)[Y][X], 210)
cek("Sobel combo-3 rerata", edge_detection(DATA_5X5, "Sobel", 3)[Y][X], 150)
cek("Sobel combo-4 magnitude", edge_detection(DATA_5X5, "Sobel", 4)[Y][X], 228)

print("\n--- Deteksi Tepi Isotropik ---")
iso_gx_k, iso_gy_k = hitung_komponen_gradien(DATA_5X5, "Isotropik")
iso_gx_raw = iso_gx_k[Y][X]
iso_gy_raw = iso_gy_k[Y][X]
iso_gx = round(abs(iso_gx_raw))
iso_gy = round(abs(iso_gy_raw))
print(f"  INFO: Isotropik K1 raw={iso_gx_raw:.3f}, K2 raw={iso_gy_raw:.3f}")
print(f"  INFO: |K1|={iso_gx}, |K2|={iso_gy}")
iso_mag = math.sqrt(iso_gx_raw**2 + iso_gy_raw**2)
iso_max = max(iso_gx, iso_gy)
iso_avg = (iso_gx + iso_gy) / 2
cek("Isotropik combo-2 maksimum (tol 3 vs PDF 177)", int(iso_max), 175, toleransi=3)
cek("Isotropik combo-3 rerata (tol 3 vs PDF 131)", int(iso_avg), 130, toleransi=3)
cek("Isotropik combo-4 magnitude (tol 3 vs PDF 196)", round(iso_mag), 194, toleransi=3)

print("\n=" * 3)
print("UJI EKUALISASI HISTOGRAM (PDF hlm. 24)")
print("=" * 60)
# Data 1x12: 2 4 3 1 3 6 4 3 1 0 3 2
# max_level=6
# Ekspektasi PDF: 2 5 4 1 4 6 5 4 1 0 4 2
data_eq = [[2, 4, 3, 1, 3, 6, 4, 3, 1, 0, 3, 2]]
hist_eq = hitung_histogram(data_eq, max_level=6)
cek("Histogram data 1x12", hist_eq, [1, 2, 2, 4, 2, 0, 1])

hasil_eq_row = histogram_equalization(data_eq, max_level=6)[0]
ekspektasi = [2, 5, 4, 1, 4, 6, 5, 4, 1, 0, 4, 2]
for idx in range(12):
    cek(f"Ekualisasi [{idx}]", hasil_eq_row[idx], ekspektasi[idx])

cek("Ekualisasi citra konstan aman", histogram_equalization([[5, 5], [5, 5]]), [[255, 255], [255, 255]])
cek("Ekualisasi citra kosong aman", histogram_equalization([]), [])

print("\n=" * 3)
print("UJI GEOMETRI (matriks kecil 3x2)")
print("=" * 60)
# Data uji: 3x2 (lebar=3, tinggi=2)
# Baris 0: [10, 20, 30]
# Baris 1: [40, 50, 60]
D = [[10, 20, 30], [40, 50, 60]]

# Flip horizontal: baris[y] dibalik
fh = flip_horizontal(D)
cek("Flip H [0][0]", fh[0][0], 30)
cek("Flip H [0][2]", fh[0][2], 10)
cek("Flip H [1][1]", fh[1][1], 50)

# Flip vertical: baris dibalik
fv = flip_vertical(D)
cek("Flip V [0][0]", fv[0][0], 40)
cek("Flip V [1][0]", fv[1][0], 10)

# Flip combined
fc = flip_combined(D)
cek("Flip C [0][0]", fc[0][0], 60)
cek("Flip C [1][2]", fc[1][2], 10)

# Rotasi 90 CW: lebar_baru=2, tinggi_baru=3
r90 = rotate_90_cw(D)
assert len(r90[0]) == 2 and len(r90) == 3, "Ukuran rotasi 90 salah"
cek("Rotasi 90 CW [0][1]", r90[0][1], 10)
cek("Rotasi 90 CW [2][0]", r90[2][0], 60)

# Rotasi 180 CW
r180 = rotate_180_cw(D)
cek("Rotasi 180 [0][0]", r180[0][0], 60)
cek("Rotasi 180 [1][2]", r180[1][2], 10)

# Rotasi bebas 0 derajat mempertahankan matriks
r0 = rotate_free(D, 0.0)
cek("Rotasi bebas 0 deg ukuran", (len(r0), len(r0[0])), (2, 3))

# Crop [1:3) x [0:2) -> lebar=2, tinggi=2
cr = crop_image(D, xl=1, yt=0, xr=3, yb=2)
cek("Crop [0][0]", cr[0][0], 20)
cek("Crop [1][1]", cr[1][1], 60)
try:
    crop_image(D, xl=2, yt=0, xr=2, yb=2)
    cek("Crop batas tidak valid ditolak", False, True)
except ValueError:
    cek("Crop batas tidak valid ditolak", True, True)

# Scale 2x horizontal, 2x vertical -> lebar=6, tinggi=4
sc = scale_image(D, sh=2.0, sv=2.0)
assert len(sc[0]) == 6 and len(sc) == 4
cek("Scale 2x [0][0]", sc[0][0], 10)
cek("Scale 2x [0][1]", sc[0][1], 10)
cek("Scale 2x [0][2]", sc[0][2], 20)
cek("Scale 2x [1][0]", sc[1][0], 10)
try:
    scale_image(D, sh=0.0, sv=2.0)
    cek("Scale sh<=0 ditolak", False, True)
except ValueError:
    cek("Scale sh<=0 ditolak", True, True)

print("\n=" * 3)
print("UJI OPERASI TITIK")
print("=" * 60)

# Brightness +50
b = adjust_brightness([[200]], 50)
cek("Brightness +50 (200->250)", b[0][0], 250)

b_over = adjust_brightness([[200]], 100)
cek("Brightness +100 (200->255 clamp)", b_over[0][0], 255)

b_neg = adjust_brightness([[10]], -50)
cek("Brightness -50 (10->0 clamp)", b_neg[0][0], 0)

# Negation
neg = negate([[100]])
cek("Negate 100->155", neg[0][0], 155)
neg0 = negate([[0]])
cek("Negate 0->255", neg0[0][0], 255)
neg255 = negate([[255]])
cek("Negate 255->0", neg255[0][0], 0)

# Contrast factor=2.0, pivot=128: Ko = 2*(Ki-128)+128
cont = adjust_contrast([[160]], 2.0)
cek("Contrast 2x (160->192 truncation)", cont[0][0], 192)

# Konversi RGB <-> Grayscale
gray_from_rgb = rgb_ke_grayscale([[(100, 150, 200)]])
cek("RGB->Grayscale (100,150,200)->140", gray_from_rgb[0][0], 140)
rgb_from_gray = grayscale_ke_rgb([[140]])
cek("Grayscale->RGB 140->(140,140,140)", rgb_from_gray[0][0], (140, 140, 140))

# Threshold
thr_on = apply_threshold([[128]], 128)
cek("Threshold >=128 -> 255", thr_on[0][0], 255)
thr_off = apply_threshold([[127]], 128)
cek("Threshold <128 -> 0", thr_off[0][0], 0)

print("\n" + "=" * 60)
print("UJI THRESHOLDING (PPT Thresholding)")
print("=" * 60)

def _baris255(data):
    return [list(b) for b in data]

# Histogram Analysis: T = intensitas pertama dengan CDF ternormalisasi > 0.5
hasil_h, t_h = histogram_analysis_threshold(DATA_5X5)
cek("Histogram Analysis T", t_h, 160)
cek("Histogram Analysis matriks hasil", hasil_h, _baris255([
    [255, 255, 255, 255, 255],
    [255, 255, 255,   0,   0],
    [255,   0,   0,   0,   0],
    [255,   0,   0,   0,   0],
    [  0,   0,   0,   0,   0]]))

# Otsu: maksimalkan varians antar-kelas
hasil_o, t_o = otsu_threshold(DATA_5X5)
cek("Otsu T (matriks 5x5)", t_o, 160)
cek("Otsu matriks hasil", hasil_o, hasil_h)

bimodal = [[10] * 4, [10] * 4, [200] * 4, [200] * 4]
hasil_b, t_b = otsu_threshold(bimodal)
cek("Otsu bimodal T", t_b, 10)
cek("Otsu bimodal baris atas -> 0", hasil_b[0], [0, 0, 0, 0])
cek("Otsu bimodal baris bawah -> 255", hasil_b[3], [255, 255, 255, 255])

# Citra seragam pada Otsu tetap aman tanpa crash
hasil_seragam, t_seragam = otsu_threshold([[100, 100], [100, 100]])
cek("Otsu citra seragam aman", (hasil_seragam, t_seragam), ([[0, 0], [0, 0]], 100))

# Adaptive Mean 3x3 (padding pantul), C=0 dan C=5
cek("Adaptive Mean 3x3 C=0 matriks", adaptive_mean_threshold(DATA_5X5, 3, 0), _baris255([
    [255, 255, 255, 255, 255],
    [255,   0,   0,   0,   0],
    [255,   0, 255, 255,   0],
    [255,   0,   0, 255,   0],
    [255,   0,   0,   0,   0]]))
cek("Adaptive Mean 3x3 C=0 piksel(2,2)=160 > 1380/9=153.3", adaptive_mean_threshold(DATA_5X5, 3, 0)[2][2], 255)
cek("Adaptive Mean 3x3 C=5 matriks", adaptive_mean_threshold(DATA_5X5, 3, 5), _baris255([
    [255, 255, 255, 255, 255],
    [255, 255, 255,   0,   0],
    [255,   0, 255, 255,   0],
    [255,   0,   0, 255,   0],
    [255,   0,   0,   0,   0]]))

# Adaptive Gaussian 3x3 (sigma = 0.8), C=0 dan C=5
cek("Adaptive Gaussian 3x3 C=0 matriks", adaptive_gaussian_threshold(DATA_5X5, 3, 0), _baris255([
    [255, 255, 255, 255, 255],
    [255,   0,   0,   0,   0],
    [  0,   0, 255, 255,   0],
    [255,   0,   0, 255,   0],
    [255,   0,   0,   0,   0]]))
cek("Adaptive Gaussian 3x3 C=5 matriks", adaptive_gaussian_threshold(DATA_5X5, 3, 5), _baris255([
    [255, 255, 255, 255, 255],
    [255, 255, 255,   0,   0],
    [255,   0, 255, 255,   0],
    [255,   0,   0, 255,   0],
    [255,   0,   0,   0,   0]]))

# Ukuran blok genap -> ValueError
try:
    adaptive_mean_threshold(DATA_5X5, 4, 2)
    cek("Blok genap ditolak (Adaptive Mean)", False, True)
except ValueError:
    cek("Blok genap ditolak (Adaptive Mean)", True, True)

try:
    adaptive_gaussian_threshold(DATA_5X5, 4, 2)
    cek("Blok genap ditolak (Adaptive Gaussian)", False, True)
except ValueError:
    cek("Blok genap ditolak (Adaptive Gaussian)", True, True)

print("\n=" * 3)
print("UJI OPERASI BINGKAI & LOGIKA (tabel kebenaran PDF hlm. 22)")
print("=" * 60)

# Blending & Deteksi Gerakan (termasuk ukuran berbeda)
bl = blend_images([[100, 200], [50, 150]], [[200, 100]], wa=0.4, wb=0.6)
cek("Blending ukuran beda -> (1x2)", (len(bl), len(bl[0])), (1, 2))
cek("Blending (0.4*100 + 0.6*200 = 160)", bl[0][0], 160)

mot = detect_motion([[100, 200]], [[150, 120]])
cek("Deteksi gerakan |100-150|=50", mot[0][0], 50)
cek("Deteksi gerakan |200-120|=80", mot[0][1], 80)

# AND
cek("AND 255,255->255", logic_and([[255]], [[255]])[0][0], 255)
cek("AND 255,0->0",     logic_and([[255]], [[0]])[0][0], 0)
cek("AND 0,255->0",     logic_and([[0]], [[255]])[0][0], 0)
cek("AND 0,0->0",       logic_and([[0]], [[0]])[0][0], 0)

# OR
cek("OR 255,255->255", logic_or([[255]], [[255]])[0][0], 255)
cek("OR 255,0->255",   logic_or([[255]], [[0]])[0][0], 255)
cek("OR 0,255->255",   logic_or([[0]], [[255]])[0][0], 255)
cek("OR 0,0->0",       logic_or([[0]], [[0]])[0][0], 0)

# XOR
cek("XOR 255,255->0",  logic_xor([[255]], [[255]])[0][0], 0)
cek("XOR 255,0->255",  logic_xor([[255]], [[0]])[0][0], 255)
cek("XOR 0,255->255",  logic_xor([[0]], [[255]])[0][0], 255)
cek("XOR 0,0->0",      logic_xor([[0]], [[0]])[0][0], 0)

# SUB
cek("SUB 255,255->0",  logic_sub([[255]], [[255]])[0][0], 0)
cek("SUB 255,0->255",  logic_sub([[255]], [[0]])[0][0], 255)
cek("SUB 0,255->0",    logic_sub([[0]], [[255]])[0][0], 0)
cek("SUB 0,0->0",      logic_sub([[0]], [[0]])[0][0], 0)

# NOT
cek("NOT 255->0",   logic_not([[255]])[0][0], 0)
cek("NOT 0->255",   logic_not([[0]])[0][0], 255)

print("\n=" * 3)
print("UJI PEMBUATAN, KARAKTERISTIK & EKSTRAKSI CITRA")
print("=" * 60)
# 1. Uji Pembuatan Citra
c_gray = buat_citra_baru(10, 8, mode="L", pola="kosong", nilai=128)
cek("Pembuatan Grayscale Lebar", len(c_gray[0]), 10)
cek("Pembuatan Grayscale Tinggi", len(c_gray), 8)
cek("Pembuatan Grayscale Nilai Dasar", get_pixel(c_gray, 0, 0), 128)

c_rgb = buat_citra_baru(6, 6, mode="RGB", pola="catur", ukuran_kotak=3,
                        warna1=(255, 0, 0), warna2=(0, 255, 0))
cek("Pembuatan RGB Lebar", len(c_rgb[0]), 6)
cek("Pembuatan RGB Tinggi", len(c_rgb), 6)
cek("Papan Catur Kotak (0,0)", get_pixel(c_rgb, 0, 0), (255, 0, 0))
cek("Papan Catur Kotak (3,0)", get_pixel(c_rgb, 3, 0), (0, 255, 0))

# 2. Uji Ekstraksi Karakteristik
info_g = ekstrak_karakteristik(c_gray)
cek("Karakteristik Gray Mode", info_g["mode"], "L")
cek("Karakteristik Gray Bit Depth", info_g["bit_depth"], 8)
cek("Karakteristik Gray Channel", info_g["jumlah_channel"], 1)
cek("Karakteristik Gray Total Piksel", info_g["total_piksel"], 80)

info_rgb = ekstrak_karakteristik(c_rgb)
cek("Karakteristik RGB Mode", info_rgb["mode"], "RGB")
cek("Karakteristik RGB Bit Depth", info_rgb["bit_depth"], 24)
cek("Karakteristik RGB Channel", info_rgb["jumlah_channel"], 3)
cek("Karakteristik RGB Total Piksel", info_rgb["total_piksel"], 36)

# 3. Uji Modifikasi & Ekstraksi Intensitas Titik (get_pixel & set_pixel)
set_pixel(c_gray, 5, 4, 210)
cek("Set/Get Intensitas Titik Gray", get_pixel(c_gray, 5, 4), 210)
set_pixel(c_rgb, 2, 2, (10, 20, 30))
cek("Set/Get Intensitas Titik RGB", get_pixel(c_rgb, 2, 2), (10, 20, 30))

# 4. Uji Simpan & Muat BMP Biner Manual (termasuk lebar non-kelipatan-4 untuk padding)
import tempfile
import os
tmp_bmp = os.path.join(tempfile.gettempdir(), "test_manual_pcd.bmp")
tmp_bmp_5 = os.path.join(tempfile.gettempdir(), "test_manual_pcd_5x5.bmp")
try:
    simpan_bmp_manual(c_rgb, tmp_bmp)
    meta_header = ekstrak_header_file(tmp_bmp)
    cek("Header Reader BMP Type", meta_header["tipe_file"], "Windows Bitmap (BMP)")
    citra_loaded, meta_loaded = muat_bmp_manual(tmp_bmp)
    cek("BMP File Header Type", meta_loaded["tipe_file"], "Windows Bitmap (BMP)")
    cek("BMP File Bit Depth", meta_loaded["bit_depth"], 24)
    cek("BMP File Lebar", len(citra_loaded[0]), 6)
    cek("BMP File Tinggi", len(citra_loaded), 6)
    cek("BMP Piksel Konsistensi (0,0)", get_pixel(citra_loaded, 0, 0), (255, 0, 0))
    cek("BMP Piksel Konsistensi (2,2)", get_pixel(citra_loaded, 2, 2), (10, 20, 30))
    cek("BMP Piksel Konsistensi (3,0)", get_pixel(citra_loaded, 3, 0), (0, 255, 0))

    # Lebar 5 (15 byte + 1 byte padding per baris)
    c_rgb_5 = buat_citra_baru(5, 5, mode="RGB", pola="gradien")
    simpan_bmp_manual(c_rgb_5, tmp_bmp_5)
    c_loaded_5, _ = muat_bmp_manual(tmp_bmp_5)
    cek("BMP Padding 5x5 roundtrip identik", c_loaded_5, c_rgb_5)

    # Uji BMP 8-bit dengan palette (biSize=108 / V4) dan lebar 5 (padding 3 byte/baris)
    import struct
    tmp_bmp8 = os.path.join(tempfile.gettempdir(), "test_manual_pcd_8bit.bmp")
    tmp_bmp_rle = os.path.join(tempfile.gettempdir(), "test_manual_pcd_rle.bmp")
    tmp_jpg_bad = os.path.join(tempfile.gettempdir(), "test_bad_pcd.jpg")
    try:
        dib_size = 108
        pal_offset = 14 + dib_size
        pix_offset = pal_offset + 256 * 4
        # 5x5 -> 5 byte + 3 byte padding = 8 byte/baris -> 40 byte piksel
        bmp8_data = bytearray()
        for y_rev in range(4, -1, -1):
            for x_col in range(5):
                bmp8_data.append((y_rev * 5 + x_col) % 2)
            bmp8_data.extend(b"\x00\x00\x00")
        file_hdr8 = struct.pack("<2sIHHI", b"BM", pix_offset + len(bmp8_data), 0, 0, pix_offset)
        dib_hdr8 = struct.pack("<IiiHHIIIIII", dib_size, 5, 5, 1, 8, 0, len(bmp8_data), 2835, 2835, 256, 0)
        dib_hdr8 = dib_hdr8 + b"\x00" * (dib_size - len(dib_hdr8))
        pal_bytes = bytearray()
        # Indeks 0 -> biru (0,0,255), indeks 1 -> merah (255,0,0) dalam urutan BGRA
        pal_bytes.extend(bytes([255, 0, 0, 0]))
        pal_bytes.extend(bytes([0, 0, 255, 0]))
        for _ in range(254):
            pal_bytes.extend(b"\x00\x00\x00\x00")
        with open(tmp_bmp8, "wb") as f:
            f.write(file_hdr8 + dib_hdr8 + pal_bytes + bmp8_data)

        c8, m8 = muat_bmp_manual(tmp_bmp8)
        cek("BMP 8-bit palette bit_depth", m8["bit_depth"], 8)
        cek("BMP 8-bit palette (0,0) biru", c8[0][0], (0, 0, 255))
        cek("BMP 8-bit palette (1,0) merah", c8[0][1], (255, 0, 0))
        cek("BMP 8-bit palette (4,4) biru", c8[4][4], (0, 0, 255))

        # Uji BMP terkompresi (kompresi=1 / RLE8) ditolak NotImplementedError
        rle_dib = struct.pack("<IiiHHIIIIII", 40, 2, 2, 1, 8, 1, 4, 2835, 2835, 0, 0)
        rle_file = struct.pack("<2sIHHI", b"BM", 58, 0, 0, 54)
        with open(tmp_bmp_rle, "wb") as f:
            f.write(rle_file + rle_dib + b"\x00\x00\x00\x00")
        try:
            muat_bmp_manual(tmp_bmp_rle)
            cek("BMP kompresi != 0 ditolak", False, True)
        except NotImplementedError:
            cek("BMP kompresi != 0 ditolak", True, True)

        # Uji ekstrak_header_file pada JPEG asli + JPEG corrupt (pj_data=0)
        jpg_asli = Path(__file__).resolve().parent.parent / "img" / "citra_input_gray.jpg"
        if jpg_asli.is_file():
            meta_jpg = ekstrak_header_file(str(jpg_asli))
            cek("Header Reader JPEG resolusi", meta_jpg["resolusi"], (100, 100))

        with open(tmp_jpg_bad, "wb") as f:
            f.write(b"\xff\xd8\xff\xe0\x00\x00\xff\xd9")
        meta_bad = ekstrak_header_file(tmp_jpg_bad)
        cek("Header Reader JPEG corrupt tidak hang", meta_bad["tipe_file"], "JPEG Image (JPG/JPEG)")
    finally:
        for f_tmp2 in (tmp_bmp8, tmp_bmp_rle, tmp_jpg_bad):
            if os.path.exists(f_tmp2):
                os.remove(f_tmp2)
finally:
    for f_tmp in (tmp_bmp, tmp_bmp_5):
        if os.path.exists(f_tmp):
            os.remove(f_tmp)

print("\n" + "=" * 60)
print("UJI PEMAMPATAN CITRA / IMAGE COMPRESSION (PDF hlm. 33-40)")
print("=" * 60)

# 1. Huffman — contoh tabel distribusi PDF hlm. 35-38
frek_pdf = {0: 790, 1: 1023, 2: 850, 3: 656, 4: 329, 5: 245, 6: 122, 7: 81}
pohon_pdf = bangun_pohon_huffman(frek_pdf)
tabel_pdf = bangun_tabel_kode_huffman(pohon_pdf)
cek("Huffman PDF kode 0", tabel_pdf[0], "00")
cek("Huffman PDF kode 1", tabel_pdf[1], "10")
cek("Huffman PDF kode 2", tabel_pdf[2], "01")
cek("Huffman PDF kode 3", tabel_pdf[3], "110")
cek("Huffman PDF kode 4", tabel_pdf[4], "1110")
cek("Huffman PDF kode 5", tabel_pdf[5], "11111")
cek("Huffman PDF kode 6", tabel_pdf[6], "111101")
cek("Huffman PDF kode 7", tabel_pdf[7], "111100")

bit_pdf_komp = sum(frek_pdf[k] * len(tabel_pdf[k]) for k in frek_pdf)
cek("Huffman PDF total bit kompresi", bit_pdf_komp, 11053)
cek("Huffman PDF rasio kompresi (3-bit)", round(hitung_rasio_kompresi(4096 * 3, bit_pdf_komp), 2), 10.05)

# Roundtrip Huffman pada matriks grayscale (DATA_5X5) dan citra homogen 1 simbol
huff_c5 = kompresi_huffman(DATA_5X5)
cek("Huffman C5 lossless (matriks identik)", huff_c5["citra_hasil"], DATA_5X5)
cek("Huffman C5 RMS == 0", huff_c5["rms"], 0.0)
cek("Huffman C5 PSNR == inf", math.isinf(huff_c5["psnr"]), True)

c_homogen = buat_citra_baru(4, 4, mode="L", pola="kosong", nilai=42)
huff_hom = kompresi_huffman(c_homogen)
cek("Huffman 1-simbol lossless", huff_hom["citra_hasil"], c_homogen)

# 2. RLE — contoh matriks 4x6 PDF hlm. 38
MATRIKS_RLE = [
    [1, 2, 1, 1, 1, 1],
    [1, 3, 4, 4, 4, 4],
    [1, 1, 3, 3, 3, 5],
    [1, 1, 1, 1, 3, 3],
]
res_rle = kompresi_rle(MATRIKS_RLE)
ekspektasi_rle = [(1, 1), (2, 1), (1, 5), (3, 1), (4, 4), (1, 2), (3, 3), (5, 1), (1, 4), (3, 2)]
cek("RLE PDF pasangan", res_rle["pasangan"], ekspektasi_rle)
cek("RLE PDF jumlah nilai", res_rle["jumlah_nilai_rle"], 20)
cek("RLE PDF lossless", res_rle["citra_hasil"], MATRIKS_RLE)

# 3. Kombinasi RLE + Huffman
res_rle_huff = kompresi_rle_huffman(MATRIKS_RLE)
cek("RLE + Huffman lossless (4x6)", res_rle_huff["citra_hasil"], MATRIKS_RLE)
res_rh_c5 = kompresi_rle_huffman(DATA_5X5)
cek("RLE + Huffman DATA_5X5 lossless", res_rh_c5["citra_hasil"], DATA_5X5)

# 4. Quantizing Compression — contoh matriks 5x13 PDF hlm. 38-40
MATRIKS_QUANT = [
    [2, 9, 6, 4, 8, 2, 6, 3, 8, 5, 9, 3, 7],
    [3, 8, 5, 4, 7, 6, 3, 8, 2, 8, 4, 7, 3],
    [3, 8, 4, 7, 4, 9, 2, 3, 8, 2, 7, 4, 9],
    [3, 9, 4, 7, 2, 7, 6, 2, 1, 6, 5, 3, 0],
    [2, 0, 4, 3, 8, 9, 5, 4, 7, 1, 2, 8, 3],
]
EKSPEKTASI_QUANT = [
    [0, 3, 2, 1, 3, 0, 2, 1, 3, 2, 3, 1, 2],
    [1, 3, 2, 1, 2, 2, 1, 3, 0, 3, 1, 2, 1],
    [1, 3, 1, 2, 1, 3, 0, 1, 3, 0, 2, 1, 3],
    [1, 3, 1, 2, 0, 2, 2, 0, 0, 2, 2, 1, 0],
    [0, 0, 1, 1, 3, 3, 2, 1, 2, 0, 0, 3, 1],
]
res_quant = kompresi_kuantisasi(MATRIKS_QUANT, jumlah_kelompok=4, bit_awal=4)
cek("Quantizing PDF matriks 5x13", res_quant["matriks_terkuantisasi"], EKSPEKTASI_QUANT)
cek("Quantizing PDF bit awal (4-bit)", res_quant["bit_asli"], 260)
cek("Quantizing PDF bit kompresi (2-bit)", res_quant["bit_kompresi"], 130)
cek("Quantizing PDF rasio kompresi", res_quant["rasio"], 50.0)
cek("Quantizing 8-bit RMS > 0", res_quant["rms"] > 0.0, True)
cek("Quantizing 8-bit PSNR terhingga", math.isfinite(res_quant["psnr"]), True)
cek("Quantizing DATA_5X5 ukuran terjaga", (len(kompresi_kuantisasi(DATA_5X5, 4)["citra_hasil"]), len(kompresi_kuantisasi(DATA_5X5, 4)["citra_hasil"][0])), (5, 5))

print("\n" + "=" * 60)
print(f"RINGKASAN: {lulus} LULUS, {gagal} GAGAL dari {lulus+gagal} uji")
print("=" * 60)
if gagal > 0:
    sys.exit(1)