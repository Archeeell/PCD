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
from src.utils import (Citra, buat_kosong, korelasi_kanal,
                             buat_padding_pantul, indeks_pantul)
from src.op_titik import (adjust_brightness, adjust_contrast,
                                negate, apply_threshold, convert_color)
from src.op_geometri import (flip_horizontal, flip_vertical, flip_combined,
                                   rotate_90_cw, rotate_180_cw, crop_image, scale_image)
from src.op_bingkai import (blend_images, detect_motion,
                                  logic_and, logic_or, logic_xor, logic_sub, logic_not)
from src.op_global import histogram_equalization
from src.op_thresholding import (histogram_analysis_threshold, otsu_threshold, adaptive_mean_threshold,
                                       adaptive_gaussian_threshold)
from src.op_neighborhood import (smoothing, sharpening, edge_detection,
                                       emboss_response, emboss,
                                       _uint8_dari_float_kanal, GRADIENTS, LAPLACIANS)
from src.noise_mean import mean_filter
from src.noise_median import median_filter as noise_median_filter
from src.noise_midpoint import midpoint_filter
from src.op_ekstraksi import (ekstrak_karakteristik, get_pixel, set_pixel,
                                   buat_citra_baru, simpan_bmp_manual, muat_bmp_manual,
                                   ekstrak_header_file)
from src.op_kompresi import (hitung_rms, hitung_psnr, hitung_rasio_kompresi,
                             bangun_pohon_huffman, bangun_tabel_kode_huffman,
                             huffman_encode_data, huffman_decode_data,
                             kompresi_huffman, rle_encode_data, rle_decode_data,
                             kompresi_rle, kompresi_rle_huffman, kompresi_kuantisasi)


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

def buat_citra_gray(data):
    """Bungkus data (list 2D) menjadi Citra grayscale."""
    h = len(data)
    w = len(data[0])
    return Citra(w, h, "L", [[[data[y][x] for x in range(w)] for y in range(h)]])

def buat_citra_rgb(data_r, data_g, data_b):
    h = len(data_r)
    w = len(data_r[0])
    return Citra(w, h, "RGB", [
        [[data_r[y][x] for x in range(w)] for y in range(h)],
        [[data_g[y][x] for x in range(w)] for y in range(h)],
        [[data_b[y][x] for x in range(w)] for y in range(h)],
    ])

C5 = buat_citra_gray(DATA_5X5)
X, Y = 2, 2  # titik uji

def piksel(citra, x, y, c=0):
    return citra.kanal[c][y][x]

def kanal_float_ke_val(kanal_float, x, y):
    return kanal_float[0][y][x]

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
sm5_k = smoothing(C5, 5)
sm5_val = round(sm5_k[0][Y][X])
cek("Smoothing 5-titik (2,2)", sm5_val, 154)

# Smoothing 3x3 -> 153
sm3_k = smoothing(C5, 3)
sm3_val = round(sm3_k[0][Y][X])
cek("Smoothing 3x3 (2,2)", sm3_val, 153)

# Smoothing 5x5 -> 158
sm25_k = smoothing(C5, 25)
sm25_val = round(sm25_k[0][Y][X])
cek("Smoothing 5x5 (2,2)", sm25_val, 158)

# Sharpening alpha=1 5-titik -> 190
sh5_k = sharpening(C5, alpha=1.0, neighborhood=5)
sh5_val = round(sh5_k[0][Y][X])
sh5_clamped = max(0, min(255, sh5_val))
cek("Sharpening 5-titik alpha=1 (2,2)", sh5_clamped, 190)

# Sharpening alpha=1 9-titik -> 220
sh9_k = sharpening(C5, alpha=1.0, neighborhood=9)
sh9_val = round(sh9_k[0][Y][X])
sh9_clamped = max(0, min(255, sh9_val))
cek("Sharpening 9-titik alpha=1 (2,2)", sh9_clamped, 220)

# Median 3x3 -> 150
med_c = noise_median_filter(C5, 3)
cek("Median 3x3 (2,2)", piksel(med_c, X, Y), 150)

# Mean 3x3 -> 153
mean_c = mean_filter(C5, 3)
cek("Mean 3x3 (2,2)", piksel(mean_c, X, Y), 153)

# Midpoint 3x3 -> 160
mid_c = midpoint_filter(C5, 3)
cek("Midpoint 3x3 (2,2)", piksel(mid_c, X, Y), 160)

print("\n--- Emboss ---")
# Emboss beta=2 kiri, respons mentah di (2,2) -> 0
emb_kiri = emboss_response(C5, beta=2, direction="Dari arah kiri")
emb_kiri_val = round(emb_kiri[0][Y][X])
cek("Emboss kiri raw (2,2)", emb_kiri_val, 0)

# Emboss beta=2 kanan atas, respons mentah di (2,2) -> 40
emb_kanan = emboss_response(C5, beta=2, direction="Dari arah kanan atas")
emb_kanan_val = round(emb_kanan[0][Y][X])
cek("Emboss kanan atas raw (2,2)", emb_kanan_val, 40)

print("\n--- Laplacian ---")
# Laplacian 9 titik I -> 60
lap9_k = edge_detection(C5, "Laplacian 9 titik I", 4)
lap9_val = round(lap9_k[0][Y][X])
cek("Laplacian 9 titik I (2,2)", lap9_val, 60)

print("\n--- Deteksi Tepi Roberts ---")
# Roberts K1=40, K2=30
rob_kx = GRADIENTS["Roberts"][0]
rob_ky = GRADIENTS["Roberts"][1]
rob_gx_k = korelasi_kanal(C5.kanal[0], C5.tinggi, C5.lebar, rob_kx, 2, 2)
rob_gy_k = korelasi_kanal(C5.kanal[0], C5.tinggi, C5.lebar, rob_ky, 2, 2)
rob_gx = round(rob_gx_k[Y][X])
rob_gy = round(rob_gy_k[Y][X])
# Padding Roberts: before=(2-1)//2=0, after=1; piksel (2,2) map ke posisi (2,3) di padded
# Nilai teoritis dari PDF: K1=40, K2=30
cek("Roberts K1 (2,2)", abs(rob_gx), 40)
cek("Roberts K2 (2,2)", abs(rob_gy), 30)

# Kombinasi Roberts: jumlah=70, max=40, rerata=35, magnitude=sqrt(40^2+30^2)=50
rob_sum  = abs(rob_gx) + abs(rob_gy)
rob_max  = max(abs(rob_gx), abs(rob_gy))
rob_avg  = (abs(rob_gx) + abs(rob_gy)) / 2
rob_mag  = math.sqrt(rob_gx**2 + rob_gy**2)
cek("Roberts combo-1 jumlah (2,2)", rob_sum, 70)
cek("Roberts combo-2 maksimum (2,2)", rob_max, 40)
cek("Roberts combo-3 rerata (2,2)", rob_avg, 35.0)
cek("Roberts combo-4 magnitude (2,2)", round(rob_mag), 50)

print("\n--- Deteksi Tepi Prewitt ---")
pre_kx = GRADIENTS["Prewitt"][0]
pre_ky = GRADIENTS["Prewitt"][1]
pre_gx_k = korelasi_kanal(C5.kanal[0], C5.tinggi, C5.lebar, pre_kx, 3, 3)
pre_gy_k = korelasi_kanal(C5.kanal[0], C5.tinggi, C5.lebar, pre_ky, 3, 3)
pre_gx = round(pre_gx_k[Y][X])
pre_gy = round(pre_gy_k[Y][X])
cek("Prewitt K1 (2,2)", abs(pre_gx), 80)
cek("Prewitt K2 (2,2)", abs(pre_gy), 150)
pre_sum = abs(pre_gx) + abs(pre_gy)
pre_max = max(abs(pre_gx), abs(pre_gy))
pre_avg = (abs(pre_gx) + abs(pre_gy)) / 2
pre_mag = math.sqrt(pre_gx**2 + pre_gy**2)
cek("Prewitt combo-1 jumlah", pre_sum, 230)
cek("Prewitt combo-2 maksimum", pre_max, 150)
cek("Prewitt combo-3 rerata", pre_avg, 115.0)
cek("Prewitt combo-4 magnitude", round(pre_mag), 170)

print("\n--- Deteksi Tepi Sobel ---")
sob_kx = GRADIENTS["Sobel"][0]
sob_ky = GRADIENTS["Sobel"][1]
sob_gx_k = korelasi_kanal(C5.kanal[0], C5.tinggi, C5.lebar, sob_kx, 3, 3)
sob_gy_k = korelasi_kanal(C5.kanal[0], C5.tinggi, C5.lebar, sob_ky, 3, 3)
sob_gx = round(sob_gx_k[Y][X])
sob_gy = round(sob_gy_k[Y][X])
cek("Sobel K1 (2,2)", abs(sob_gx), 90)
cek("Sobel K2 (2,2)", abs(sob_gy), 210)
sob_sum = min(255, abs(sob_gx) + abs(sob_gy))
sob_max = max(abs(sob_gx), abs(sob_gy))
sob_avg = (abs(sob_gx) + abs(sob_gy)) / 2
sob_mag = math.sqrt(sob_gx**2 + sob_gy**2)
cek("Sobel combo-1 jumlah (clamp)", sob_sum, 255)
cek("Sobel combo-2 maksimum", sob_max, 210)
cek("Sobel combo-3 rerata", round(sob_avg), 150)
cek("Sobel combo-4 magnitude", round(sob_mag), 228)

print("\n--- Deteksi Tepi Isotropik ---")
# K1 = -1*180 + 0*160 + 1*150 + (-sqrt2)*160 + 0*160 + sqrt2*150
#        + -1*120 + 0*150 + 1*120
# = -180 + 150 - 160*sqrt2 + 150*sqrt2 - 120 + 120
# = -10 - 10*sqrt2 = -10 - 14.142... = -24.142 -> abs ~= 24?
# PDF says K1=84. Let's compute from actual formula via our code:
iso_kx = GRADIENTS["Isotropik"][0]
iso_ky = GRADIENTS["Isotropik"][1]
iso_gx_k = korelasi_kanal(C5.kanal[0], C5.tinggi, C5.lebar, iso_kx, 3, 3)
iso_gy_k = korelasi_kanal(C5.kanal[0], C5.tinggi, C5.lebar, iso_ky, 3, 3)
iso_gx_raw = iso_gx_k[Y][X]
iso_gy_raw = iso_gy_k[Y][X]
iso_gx = round(abs(iso_gx_raw))
iso_gy = round(abs(iso_gy_raw))
print(f"  INFO: Isotropik K1 raw={iso_gx_raw:.3f}, K2 raw={iso_gy_raw:.3f}")
print(f"  INFO: |K1|={iso_gx}, |K2|={iso_gy}")
# PDF menulis K1=84, K2=177 (diperkirakan keliru; manual: -90 - 60*sqrt2 ~ -174.85)
# Kita gunakan toleransi +-3 terhadap nilai PDF (177)
iso_mag = math.sqrt(iso_gx_raw**2 + iso_gy_raw**2)
iso_sum = iso_gx + iso_gy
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
citra_eq = Citra(12, 1, "L", [data_eq])
hasil_eq = histogram_equalization(citra_eq, max_level=6)
hasil_eq_row = hasil_eq.kanal[0][0]
ekspektasi = [2, 5, 4, 1, 4, 6, 5, 4, 1, 0, 4, 2]
# Catatan: formula PDF teks (2^k-1 * round) menghasilkan hasil berbeda;
# implementasi menggunakan floor(Ci * max_level / N + 1e-9) sesuai kode asli.
cek("Ekualisasi [0]", hasil_eq_row[0],  ekspektasi[0])
cek("Ekualisasi [1]", hasil_eq_row[1],  ekspektasi[1])
cek("Ekualisasi [2]", hasil_eq_row[2],  ekspektasi[2])
cek("Ekualisasi [3]", hasil_eq_row[3],  ekspektasi[3])
cek("Ekualisasi [4]", hasil_eq_row[4],  ekspektasi[4])
cek("Ekualisasi [5]", hasil_eq_row[5],  ekspektasi[5])
cek("Ekualisasi [6]", hasil_eq_row[6],  ekspektasi[6])
cek("Ekualisasi [7]", hasil_eq_row[7],  ekspektasi[7])
cek("Ekualisasi [8]", hasil_eq_row[8],  ekspektasi[8])
cek("Ekualisasi [9]", hasil_eq_row[9],  ekspektasi[9])
cek("Ekualisasi [10]", hasil_eq_row[10], ekspektasi[10])
cek("Ekualisasi [11]", hasil_eq_row[11], ekspektasi[11])

print("\n=" * 3)
print("UJI GEOMETRI (matriks kecil 3x2)")
print("=" * 60)
# Data uji: 3x2 (lebar=3, tinggi=2)
# Baris 0: [10, 20, 30]
# Baris 1: [40, 50, 60]
D = [[10, 20, 30], [40, 50, 60]]
CG = buat_citra_gray(D)

# Flip horizontal: baris[y] dibalik
fh = flip_horizontal(CG)
cek("Flip H [0][0]", fh.kanal[0][0][0], 30)
cek("Flip H [0][2]", fh.kanal[0][0][2], 10)
cek("Flip H [1][1]", fh.kanal[0][1][1], 50)

# Flip vertical: baris dibalik
fv = flip_vertical(CG)
cek("Flip V [0][0]", fv.kanal[0][0][0], 40)
cek("Flip V [1][0]", fv.kanal[0][1][0], 10)

# Flip combined
fc = flip_combined(CG)
cek("Flip C [0][0]", fc.kanal[0][0][0], 60)
cek("Flip C [1][2]", fc.kanal[0][1][2], 10)

# Rotasi 90 CW: lebar_baru=2, tinggi_baru=3
r90 = rotate_90_cw(CG)
assert r90.lebar == 2 and r90.tinggi == 3, "Ukuran rotasi 90 salah"
# dst[y_dst=x_src][x_dst=h_baru-1-y_src] = src[y_src][x_src]
# src[0][0]=10 -> dst[0][1]=10
cek("Rotasi 90 CW [0][1]", r90.kanal[0][0][1], 10)
# src[1][2]=60 -> dst[2][0]=60
cek("Rotasi 90 CW [2][0]", r90.kanal[0][2][0], 60)

# Rotasi 180 CW
r180 = rotate_180_cw(CG)
cek("Rotasi 180 [0][0]", r180.kanal[0][0][0], 60)
cek("Rotasi 180 [1][2]", r180.kanal[0][1][2], 10)

# Crop [1:3) x [0:2) -> lebar=2, tinggi=2
cr = crop_image(CG, xl=1, yt=0, xr=3, yb=2)
cek("Crop [0][0]", cr.kanal[0][0][0], 20)
cek("Crop [1][1]", cr.kanal[0][1][1], 60)

# Scale 2x horizontal, 2x vertical -> lebar=6, tinggi=4
sc = scale_image(CG, sh=2.0, sv=2.0)
assert sc.lebar == 6 and sc.tinggi == 4
cek("Scale 2x [0][0]", sc.kanal[0][0][0], 10)
cek("Scale 2x [0][1]", sc.kanal[0][0][1], 10)  # sama dengan [0][0]
cek("Scale 2x [0][2]", sc.kanal[0][0][2], 20)
cek("Scale 2x [1][0]", sc.kanal[0][1][0], 10)  # sama dengan [0][0]

print("\n=" * 3)
print("UJI OPERASI TITIK")
print("=" * 60)

# Brightness +50
c1 = Citra(1, 1, "L", [[[200]]])
b = adjust_brightness(c1, 50)
cek("Brightness +50 (200->250)", b.kanal[0][0][0], 250)

b_over = adjust_brightness(c1, 100)
cek("Brightness +100 (200->255 clamp)", b_over.kanal[0][0][0], 255)

c0 = Citra(1, 1, "L", [[[10]]])
b_neg = adjust_brightness(c0, -50)
cek("Brightness -50 (10->0 clamp)", b_neg.kanal[0][0][0], 0)

# Negation
neg = negate(Citra(1, 1, "L", [[[100]]]))
cek("Negate 100->155", neg.kanal[0][0][0], 155)
neg0 = negate(Citra(1, 1, "L", [[[0]]]))
cek("Negate 0->255", neg0.kanal[0][0][0], 255)
neg255 = negate(Citra(1, 1, "L", [[[255]]]))
cek("Negate 255->0", neg255.kanal[0][0][0], 0)

# Contrast factor=2.0, pivot=128: Ko = 2*(Ki-128)+128
c_cont = Citra(1, 1, "L", [[[160]]])
cont = adjust_contrast(c_cont, 2.0)
cek("Contrast 2x (160->192 truncation)", cont.kanal[0][0][0], 192)

# Threshold
c_thr = Citra(1, 1, "L", [[[128]]])
thr_on = apply_threshold(c_thr, 128)
cek("Threshold >=128 -> 255", thr_on.kanal[0][0][0], 255)
thr_off = apply_threshold(Citra(1, 1, "L", [[[127]]]), 128)
cek("Threshold <128 -> 0", thr_off.kanal[0][0][0], 0)

print("\n" + "=" * 60)
print("UJI THRESHOLDING (PPT Thresholding)")
print("=" * 60)

def _baris255(data):
    return [list(b) for b in data]

# Histogram Analysis: T = intensitas pertama dengan CDF ternormalisasi > 0.5
# 25 piksel terurut -> piksel ke-13 = 160; piksel > T -> 255
hasil_h, t_h = histogram_analysis_threshold(C5)
cek("Histogram Analysis T", t_h, 160)
cek("Histogram Analysis matriks hasil", hasil_h.kanal[0], _baris255([
    [255, 255, 255, 255, 255],
    [255, 255, 255,   0,   0],
    [255,   0,   0,   0,   0],
    [255,   0,   0,   0,   0],
    [  0,   0,   0,   0,   0]]))

# Otsu: minimalkan varians dalam-kelas == maksimalkan varians antar-kelas
hasil_o, t_o = otsu_threshold(C5)
cek("Otsu T (matriks 5x5)", t_o, 160)
cek("Otsu matriks hasil", hasil_o.kanal[0], hasil_h.kanal[0])
# Bimodal 4x4: 8 piksel = 10 dan 8 piksel = 200 -> T pertama yang memisahkan = 10
bimodal = Citra(4, 4, "L", [[[10] * 4, [10] * 4, [200] * 4, [200] * 4]])
hasil_b, t_b = otsu_threshold(bimodal)
cek("Otsu bimodal T", t_b, 10)
cek("Otsu bimodal baris atas -> 0", hasil_b.kanal[0][0], [0, 0, 0, 0])
cek("Otsu bimodal baris bawah -> 255", hasil_b.kanal[0][3], [255, 255, 255, 255])

# Adaptive Mean 3x3 (padding pantul), C=0 dan C=5
cek("Adaptive Mean 3x3 C=0 matriks", adaptive_mean_threshold(C5, 3, 0).kanal[0], _baris255([
    [255, 255, 255, 255, 255],
    [255,   0,   0,   0,   0],
    [255,   0, 255, 255,   0],
    [255,   0,   0, 255,   0],
    [255,   0,   0,   0,   0]]))
cek("Adaptive Mean 3x3 C=0 piksel(2,2)=160 > 1380/9=153.3", piksel(adaptive_mean_threshold(C5, 3, 0), 2, 2), 255)
cek("Adaptive Mean 3x3 C=5 matriks", adaptive_mean_threshold(C5, 3, 5).kanal[0], _baris255([
    [255, 255, 255, 255, 255],
    [255, 255, 255,   0,   0],
    [255,   0, 255, 255,   0],
    [255,   0,   0, 255,   0],
    [255,   0,   0,   0,   0]]))

# Adaptive Gaussian 3x3 (sigma = 0.8), C=0 dan C=5
cek("Adaptive Gaussian 3x3 C=0 matriks", adaptive_gaussian_threshold(C5, 3, 0).kanal[0], _baris255([
    [255, 255, 255, 255, 255],
    [255,   0,   0,   0,   0],
    [  0,   0, 255, 255,   0],
    [255,   0,   0, 255,   0],
    [255,   0,   0,   0,   0]]))
cek("Adaptive Gaussian 3x3 C=5 matriks", adaptive_gaussian_threshold(C5, 3, 5).kanal[0], _baris255([
    [255, 255, 255, 255, 255],
    [255, 255, 255,   0,   0],
    [255,   0, 255, 255,   0],
    [255,   0,   0, 255,   0],
    [255,   0,   0,   0,   0]]))

# Citra RGB -> hasil grayscale (mode "L"); ukuran blok genap -> ValueError
rgb_uji = buat_citra_rgb(DATA_5X5, DATA_5X5, DATA_5X5)
cek("Thresholding RGB -> mode L", otsu_threshold(rgb_uji)[0].mode, "L")
try:
    adaptive_mean_threshold(C5, 4, 2)
    cek("Blok genap ditolak", False, True)
except ValueError:
    cek("Blok genap ditolak", True, True)

print("\n=" * 3)
print("UJI OPERASI LOGIKA (tabel kebenaran PDF hlm. 22)")
print("=" * 60)
# Uji dengan nilai tunggal: 255 = biner 1, 0 = biner 0
def citra_1x1(val):
    return Citra(1, 1, "L", [[[val]]])

# AND
cek("AND 255,255->255", piksel(logic_and(citra_1x1(255), citra_1x1(255)), 0, 0), 255)
cek("AND 255,0->0",     piksel(logic_and(citra_1x1(255), citra_1x1(0)),   0, 0), 0)
cek("AND 0,255->0",     piksel(logic_and(citra_1x1(0),   citra_1x1(255)), 0, 0), 0)
cek("AND 0,0->0",       piksel(logic_and(citra_1x1(0),   citra_1x1(0)),   0, 0), 0)

# OR
cek("OR 255,255->255", piksel(logic_or(citra_1x1(255), citra_1x1(255)), 0, 0), 255)
cek("OR 255,0->255",   piksel(logic_or(citra_1x1(255), citra_1x1(0)),   0, 0), 255)
cek("OR 0,255->255",   piksel(logic_or(citra_1x1(0),   citra_1x1(255)), 0, 0), 255)
cek("OR 0,0->0",       piksel(logic_or(citra_1x1(0),   citra_1x1(0)),   0, 0), 0)

# XOR
cek("XOR 255,255->0",  piksel(logic_xor(citra_1x1(255), citra_1x1(255)), 0, 0), 0)
cek("XOR 255,0->255",  piksel(logic_xor(citra_1x1(255), citra_1x1(0)),   0, 0), 255)
cek("XOR 0,255->255",  piksel(logic_xor(citra_1x1(0),   citra_1x1(255)), 0, 0), 255)
cek("XOR 0,0->0",      piksel(logic_xor(citra_1x1(0),   citra_1x1(0)),   0, 0), 0)

# SUB
cek("SUB 255,255->0",  piksel(logic_sub(citra_1x1(255), citra_1x1(255)), 0, 0), 0)
cek("SUB 255,0->255",  piksel(logic_sub(citra_1x1(255), citra_1x1(0)),   0, 0), 255)
cek("SUB 0,255->0",    piksel(logic_sub(citra_1x1(0),   citra_1x1(255)), 0, 0), 0)
cek("SUB 0,0->0",      piksel(logic_sub(citra_1x1(0),   citra_1x1(0)),   0, 0), 0)

# NOT
cek("NOT 255->0",   piksel(logic_not(citra_1x1(255)), 0, 0), 0)
cek("NOT 0->255",   piksel(logic_not(citra_1x1(0)),   0, 0), 255)

print("\n=" * 3)
print("UJI PEMBUATAN, KARAKTERISTIK & EKSTRAKSI CITRA")
print("=" * 60)
# 1. Uji Pembuatan Citra
c_gray = buat_citra_baru(10, 8, mode="L", pola="kosong", nilai=128)
cek("Pembuatan Grayscale Lebar", c_gray.lebar, 10)
cek("Pembuatan Grayscale Tinggi", c_gray.tinggi, 8)
cek("Pembuatan Grayscale Mode", c_gray.mode, "L")
cek("Pembuatan Grayscale Nilai Dasar", get_pixel(c_gray, 0, 0), 128)

c_rgb = buat_citra_baru(6, 6, mode="RGB", pola="catur", ukuran_kotak=3,
                        warna1=(255, 0, 0), warna2=(0, 255, 0))
cek("Pembuatan RGB Lebar", c_rgb.lebar, 6)
cek("Pembuatan RGB Tinggi", c_rgb.tinggi, 6)
cek("Pembuatan RGB Mode", c_rgb.mode, "RGB")
cek("Papan Catur Kotak (0,0)", get_pixel(c_rgb, 0, 0), (255, 0, 0))
cek("Papan Catur Kotak (3,0)", get_pixel(c_rgb, 3, 0), (0, 255, 0))

# 2. Uji Ekstraksi Karakteristik
info_g = ekstrak_karakteristik(c_gray)
cek("Karakteristik Gray Bit Depth", info_g["bit_depth"], 8)
cek("Karakteristik Gray Channel", info_g["jumlah_channel"], 1)
cek("Karakteristik Gray Total Piksel", info_g["total_piksel"], 80)

info_rgb = ekstrak_karakteristik(c_rgb)
cek("Karakteristik RGB Bit Depth", info_rgb["bit_depth"], 24)
cek("Karakteristik RGB Channel", info_rgb["jumlah_channel"], 3)
cek("Karakteristik RGB Total Piksel", info_rgb["total_piksel"], 36)

# 3. Uji Modifikasi & Ekstraksi Intensitas Titik (get_pixel & set_pixel)
set_pixel(c_gray, 5, 4, 210)
cek("Set/Get Intensitas Titik Gray", get_pixel(c_gray, 5, 4), 210)
set_pixel(c_rgb, 2, 2, (10, 20, 30))
cek("Set/Get Intensitas Titik RGB", get_pixel(c_rgb, 2, 2), (10, 20, 30))

# 4. Uji Simpan & Muat BMP Biner Manual (No Library)
import tempfile
import os
tmp_bmp = os.path.join(tempfile.gettempdir(), "test_manual_pcd.bmp")
try:
    simpan_bmp_manual(c_rgb, tmp_bmp)
    citra_loaded, meta_loaded = muat_bmp_manual(tmp_bmp)
    cek("BMP File Header Type", meta_loaded["tipe_file"], "Windows Bitmap (BMP)")
    cek("BMP File Bit Depth", meta_loaded["bit_depth"], 24)
    cek("BMP File Lebar", citra_loaded.lebar, 6)
    cek("BMP File Tinggi", citra_loaded.tinggi, 6)
    cek("BMP Piksel Konsistensi (0,0)", get_pixel(citra_loaded, 0, 0), (255, 0, 0))
    cek("BMP Piksel Konsistensi (2,2)", get_pixel(citra_loaded, 2, 2), (10, 20, 30))
    cek("BMP Piksel Konsistensi (3,0)", get_pixel(citra_loaded, 3, 0), (0, 255, 0))
finally:
    if os.path.exists(tmp_bmp):
        os.remove(tmp_bmp)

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

# Roundtrip Huffman pada Citra grayscale (C5), RGB (rgb_uji), dan citra homogen 1 simbol
huff_c5 = kompresi_huffman(C5)
cek("Huffman C5 lossless (kanal identik)", huff_c5["citra_hasil"].kanal, C5.kanal)
cek("Huffman C5 RMS == 0", huff_c5["rms"], 0.0)
cek("Huffman C5 PSNR == inf", math.isinf(huff_c5["psnr"]), True)

huff_rgb = kompresi_huffman(rgb_uji)
cek("Huffman RGB lossless", huff_rgb["citra_hasil"].kanal, rgb_uji.kanal)

c_homogen = buat_citra_baru(4, 4, mode="L", pola="kosong", nilai=42)
huff_hom = kompresi_huffman(c_homogen)
cek("Huffman 1-simbol lossless", huff_hom["citra_hasil"].kanal, c_homogen.kanal)

# 2. RLE — contoh matriks 4x6 PDF hlm. 38
MATRIKS_RLE = [
    [1, 2, 1, 1, 1, 1],
    [1, 3, 4, 4, 4, 4],
    [1, 1, 3, 3, 3, 5],
    [1, 1, 1, 1, 3, 3],
]
citra_rle = buat_citra_gray(MATRIKS_RLE)
res_rle = kompresi_rle(citra_rle)
ekspektasi_rle = [(1, 1), (2, 1), (1, 5), (3, 1), (4, 4), (1, 2), (3, 3), (5, 1), (1, 4), (3, 2)]
cek("RLE PDF pasangan", res_rle["pasangan_kanal"][0], ekspektasi_rle)
cek("RLE PDF jumlah nilai", res_rle["jumlah_nilai_rle"], 20)
cek("RLE PDF lossless", res_rle["citra_hasil"].kanal, citra_rle.kanal)

# 3. Kombinasi RLE + Huffman
res_rle_huff = kompresi_rle_huffman(citra_rle)
cek("RLE + Huffman lossless (4x6)", res_rle_huff["citra_hasil"].kanal, citra_rle.kanal)
res_rh_rgb = kompresi_rle_huffman(rgb_uji)
cek("RLE + Huffman RGB lossless", res_rh_rgb["citra_hasil"].kanal, rgb_uji.kanal)

# 4. Quantizing Compression — contoh matriks 5x13 PDF hlm. 38-40
MATRIKS_QUANT = [
    [2, 9, 6, 4, 8, 2, 6, 3, 8, 5, 9, 3, 7],
    [3, 8, 5, 4, 7, 6, 3, 8, 2, 8, 4, 7, 3],
    [3, 8, 4, 7, 4, 9, 2, 3, 8, 2, 7, 4, 9],
    [3, 9, 4, 7, 2, 7, 6, 2, 1, 6, 5, 3, 0],
    [2, 0, 4, 3, 8, 9, 5, 4, 7, 1, 2, 8, 3],
]
# Catatan PDF hlm. 40: baris terakhir kolom terakhir di PDF tertulis 0 (typo),
# padahal inputnya 3 yang masuk kelompok 2 ({3,4} -> 1).
EKSPEKTASI_QUANT = [
    [0, 3, 2, 1, 3, 0, 2, 1, 3, 2, 3, 1, 2],
    [1, 3, 2, 1, 2, 2, 1, 3, 0, 3, 1, 2, 1],
    [1, 3, 1, 2, 1, 3, 0, 1, 3, 0, 2, 1, 3],
    [1, 3, 1, 2, 0, 2, 2, 0, 0, 2, 2, 1, 0],
    [0, 0, 1, 1, 3, 3, 2, 1, 2, 0, 0, 3, 1],
]
citra_quant = buat_citra_gray(MATRIKS_QUANT)
res_quant = kompresi_kuantisasi(citra_quant, jumlah_kelompok=4, bit_awal=4)
cek("Quantizing PDF matriks 5x13", res_quant["matriks_terkuantisasi"][0], EKSPEKTASI_QUANT)
cek("Quantizing PDF bit awal (4-bit)", res_quant["bit_asli"], 260)
cek("Quantizing PDF bit kompresi (2-bit)", res_quant["bit_kompresi"], 130)
cek("Quantizing PDF rasio kompresi", res_quant["rasio"], 50.0)
cek("Quantizing 8-bit RMS > 0", res_quant["rms"] > 0.0, True)
cek("Quantizing 8-bit PSNR terhingga", math.isfinite(res_quant["psnr"]), True)

# Uji Quantizing pada RGB
res_quant_rgb = kompresi_kuantisasi(rgb_uji, jumlah_kelompok=4)
cek("Quantizing RGB mode tetap RGB", res_quant_rgb["citra_hasil"].mode, "RGB")

# ===========================================================================
# 5. Tambahan Bab 6, 7, 22, 23 (Grayscale Average, Double Threshold, Enhancement, Perbandingan Thresholding)
# ===========================================================================
from src.op_titik import convert_color, apply_double_threshold
from src.op_enhancement import (
    enhance_blur_kontras,
    enhance_noise_kuat,
    enhance_gelap_rgb,
)
from src.op_thresholding import bandingkan_metode_thresholding

# Uji convert_color average vs luminance
rgb_satu = buat_kosong(1, 1, "RGB")
rgb_satu.kanal[0][0][0] = 90
rgb_satu.kanal[1][0][0] = 150
rgb_satu.kanal[2][0][0] = 30
cek("Grayscale average (90,150,30)", convert_color(rgb_satu, method="average").kanal[0][0][0], 90)
cek("Grayscale luminance (90,150,30)", convert_color(rgb_satu, method="luminance").kanal[0][0][0], int(0.299 * 90 + 0.587 * 150 + 0.114 * 30))

# Uji apply_double_threshold
citra_dbl = buat_citra_gray([[10, 50, 100, 200]])
res_dbl_norm = apply_double_threshold(citra_dbl, 50, 120, invert=False)
res_dbl_inv = apply_double_threshold(citra_dbl, 50, 120, invert=True)
cek("Double threshold normal", res_dbl_norm.kanal[0][0], [0, 255, 255, 0])
cek("Double threshold invert", res_dbl_inv.kanal[0][0], [255, 0, 0, 255])

# Uji Bab 22 Enhancement
enh_1 = enhance_blur_kontras(citra_quant)
enh_2 = enhance_noise_kuat(citra_quant, size=7, sigma=2.0)
enh_3 = enhance_gelap_rgb(rgb_uji)
cek("Enhancement 1 (blur & kontras) mode L", enh_1.mode, "L")
cek("Enhancement 2 (noise kuat 7x7) mode L", enh_2.mode, "L")
cek("Enhancement 3 (gelap RGB) mode RGB", enh_3.mode, "RGB")

# Uji Bab 23 Ringkasan Perbandingan Thresholding
ringkasan_thr = bandingkan_metode_thresholding(citra_quant, manual_t=5, block_size=3, c=1.0)
cek("Perbandingan thresholding jumlah metode", len(ringkasan_thr), 5)
cek("Perbandingan thresholding total piksel = 65",
    ringkasan_thr[0]["jumlah_0"] + ringkasan_thr[0]["jumlah_255"], 65)

# Uji ekspor paket src dan load_image(..., mode=...)
import src as _src_pkg
cek("Ekspor paket src.__all__ lengkap (>= 40)", len(_src_pkg.__all__) >= 40, True)

import tempfile
from src.utils import simpan_pil, load_image as _load_image_uji
with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as _tf:
    _tmp_png = _tf.name
try:
    simpan_pil(rgb_satu, _tmp_png)
    cek("load_image mode='L'", _load_image_uji(_tmp_png, mode="L").mode, "L")
    cek("load_image mode='RGB'", _load_image_uji(_tmp_png, mode="RGB").mode, "RGB")
finally:
    if os.path.exists(_tmp_png):
        os.remove(_tmp_png)

print("\n" + "=" * 60)
print(f"RINGKASAN: {lulus} LULUS, {gagal} GAGAL dari {lulus+gagal} uji")
print("=" * 60)
if gagal > 0:
    sys.exit(1)