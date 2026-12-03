# NoLibrary — Versi Manual tanpa NumPy (`PCD-Archell`)

Cabang `NoLibrary` dari repositori [Archeeell/PCD](https://github.com/Archeeell/PCD).
Seluruh komputasi pengolahan citra ditulis secara manual menggunakan **loop piksel Python murni dan formula dari materi kuliah Pengolahan Citra Digital (Bab 1–23)**, tanpa `numpy`, `cv2`, `scipy`, atau modul pemrosesan `PIL` (`ImageOps`, `ImageFilter`, `ImageEnhance`, dll.).

---

## Struktur Direktori

```text
PCD-Archell/
├── img/                        # Kumpulan citra uji (grayscale, RGB, noise, dll.)
├── src/
│   ├── __init__.py             # Ekspor publik seluruh fungsi utama (57 simbol di __all__)
│   ├── utils.py                # Kelas Citra, I/O, padding pantul, korelasi, histogram, CLI helper
│   ├── op_ekstraksi.py         # Bab 1–2: Ekstraksi karakteristik, header file, BMP manual
│   ├── op_titik.py             # Bab 3–7 & 23: Operasi titik, grayscale, thresholding tunggal & ganda
│   ├── op_geometri.py          # Bab 8–10: Flip, rotasi, crop, scale
│   ├── op_bingkai.py           # Bab 11–13: Blending, deteksi gerakan, logika biner
│   ├── op_global.py            # Bab 14–15: Histogram & ekualisasi histogram
│   ├── op_neighborhood.py      # Bab 16–20: Deteksi tepi, emboss, smoothing, sharpening, median
│   ├── noise_mean.py           # Bab 21: Mean filter
│   ├── noise_median.py         # Bab 21: Median filter
│   ├── noise_midpoint.py       # Bab 21: Midpoint filter
│   ├── noise_gaussian.py       # Bab 21: Gaussian filter
│   ├── op_kompresi.py          # Kompresi Huffman, RLE, RLE+Huffman, Kuantisasi, RMS & PSNR
│   ├── op_enhancement.py       # Bab 22: Image Enhancement multi-tahap
│   └── op_thresholding.py      # Bab 23: Thresholding global & adaptif + perbandingan metode
├── tests/
│   └── uji_materi.py           # Suite pengujian otomatis lengkap (165 uji)
├── requirements.txt            # Dependensi minimal: pillow, matplotlib
└── README-NoLibrary.md         # Dokumentasi lengkap cabang NoLibrary
```

---

## Cara Menjalankan (Pola NoMain & Paket `src`)

Setiap modul di `src/` mendukung pola *dual-import* (`if __package__ in (None, ""): ... else: ...`) sehingga dapat dijalankan langsung secara mandiri maupun diimpor sebagai paket `src`:

```bash
# 1. Instal dependensi (hanya pillow & matplotlib untuk I/O dan visualisasi)
pip install -r requirements.txt

# 2. Jalankan modul secara langsung (standalone)
python src/op_ekstraksi.py
python src/op_titik.py
python src/op_geometri.py
python src/op_bingkai.py
python src/op_global.py
python src/op_thresholding.py
python src/op_neighborhood.py
python src/op_kompresi.py
python src/op_enhancement.py
python src/noise_mean.py
python src/noise_median.py
python src/noise_midpoint.py
python src/noise_gaussian.py

# 3. Jalankan seluruh suite pengujian (165 uji, tanpa pytest)
python tests/uji_materi.py
```

### Impor melalui Paket `src`

Seluruh fungsi utama diekspor melalui `src/__init__.py` (`src.__all__`):

```python
from src import (
    Citra,
    load_image,
    convert_color,
    apply_double_threshold,
    otsu_threshold,
    adaptive_mean_threshold,
    enhance_blur_kontras,
    kompresi_huffman,
)
```

---

## Representasi Citra (Kelas `Citra`)

| Atribut | Tipe | Keterangan |
|---|---|---|
| `lebar` | `int` | Jumlah kolom |
| `tinggi` | `int` | Jumlah baris |
| `mode` | `str` | `"L"` = grayscale, `"RGB"` = warna |
| `kanal` | `list` | `kanal[c][y][x]` = nilai piksel `int` `0–255` |

Piksel dibaca **sekali** saat `load_image(filepath, mode=None)` via `getpixel`; semua operasi bekerja pada list Python biasa; hasil ditulis kembali ke PIL hanya via `ke_pil()` untuk tampilan/simpan.

---

## Referensi Modul & API (Bab 1–23)

### 1. `src/utils.py` — Utilitas Inti
- `load_image(filepath, mode=None) -> Citra`: Memuat citra; jika `mode` diisi (`"L"`/`"RGB"`), citra dikonversi ke mode tersebut. Jika `mode=None`, mode selain `L`/`RGB` dikonversi ke `RGB`.
- `run_standalone(operation, mode=None)`: Menjalankan satu modul operasi secara interaktif pada citra dari `img/`.
- `buat_kosong(lebar, tinggi, mode="RGB") -> Citra`, `salin(citra) -> Citra`, `klem(val) -> int`.
- `indeks_pantul(i, n) -> int`, `buat_padding_pantul(kanal, pad) -> list`, `korelasi_kanal(kanal, kernel) -> list[list[float]]`.
- `compute_histogram(citra) -> dict` (`{'gray': ...}` atau `{'r': ..., 'g': ..., 'b': ...}`).

### 2. `src/op_ekstraksi.py` — Bab 1–2 (Ekstraksi & BMP Manual)
- `ekstrak_karakteristik(citra) -> dict`: Dimensi, mode, jumlah piksel, min/max/rata-rata intensitas.
- `format_laporan_karakteristik(info, nama_sumber="Citra Aktif") -> str`: Format laporan teks.
- `ekstrak_header_file(filepath) -> dict`: Membaca header file biner (BMP/PNG/JPEG).
- `buat_citra_baru(lebar, tinggi, mode="RGB", pola="kosong", nilai=0, **kwargs) -> Citra`: Membuat citra sintetis (`kosong`, `gradien`, `catur`, dll.).
- `simpan_bmp_manual(citra, filepath)` & `muat_bmp_manual(filepath) -> Citra`: Baca/tulis format BMP 24-bit/8-bit secara manual.

### 3. `src/op_titik.py` — Bab 3–7 & Bab 23 (Operasi Titik)
- `adjust_brightness(citra, value) -> Citra`: Penambahan kecerahan `Ko = klem(Ki + value)`.
- `adjust_contrast(citra, factor, pivot=128) -> Citra`: Kontras `Ko = int(klem(factor * (Ki - pivot) + pivot))`.
- `negate(citra, cetak_tabel=False, verbose=False) -> Citra`: Negasi `Ko = 255 - Ki`.
- `convert_color(citra, method="luminance") -> Citra`: Konversi RGB → `L` (`luminance`: `0.299R + 0.587G + 0.114B`, atau `average`: `(R + G + B) / 3`).
- `apply_threshold(citra, threshold_val) -> Citra`: Pengambangan tunggal (`255` jika `Ki >= T`, else `0`).
- `apply_double_threshold(citra, low_thresh, high_thresh, invert=False) -> Citra`: Pengambangan ganda pada rentang `[low_thresh, high_thresh]`.

### 4. `src/op_geometri.py` — Bab 8–10 (Transformasi Geometri)
- `flip_horizontal(citra)`, `flip_vertical(citra)`, `flip_combined(citra)`
- `rotate_90_cw(citra)`, `rotate_180_cw(citra)`, `rotate_free(citra, angle_degrees)`
- `crop_image(citra, xl, yt, xr, yb)`, `scale_image(citra, sh, sv)`

### 5. `src/op_bingkai.py` — Bab 11–13 (Operasi Dua Bingkai & Logika)
- `blend_images(citra_a, citra_b, wa, wb) -> Citra`
- `detect_motion(citra_a, citra_b) -> Citra`
- `logic_and(citra_a, citra_b)`, `logic_or(citra_a, citra_b)`, `logic_xor(citra_a, citra_b)`, `logic_sub(citra_a, citra_b)`, `logic_not(citra_a)`

### 6. `src/op_global.py` — Bab 14–15 (Operasi Global)
- `histogram_equalization(citra, max_level=255) -> Citra`: Ekualisasi histogram per kanal menggunakan LUT kumulatif.
- `show_histogram(citra)`: Menampilkan histogram via `matplotlib`.

### 7. `src/op_neighborhood.py` — Bab 16–20 (Operasi Bertetangga)
- `edge_detection(citra, operator="Sobel", combination=4) -> Citra`: Mendukung `Roberts`, `Prewitt`, `Sobel`, `Isotropik`, serta `Laplacian` (5 titik, 9 titik I, 9 titik II) dengan kombinasi `1` (Add), `2` (Max), `3` (Mean), `4` (Magnitude Euclidean).
- `smoothing(citra, neighborhood=3) -> Citra`: 5-titik, `3x3`, dan `5x5` penuh.
- `sharpening(citra, alpha=1.0, neighborhood=5) -> list`: Mengembalikan list kanal float hasil penajaman 5-titik atau 9-titik.
- `median_filter(citra, window=3) -> Citra`
- `emboss_response(citra, beta=2, direction="Dari arah kiri")` & `emboss(citra, beta=2, direction="Dari arah kiri") -> Citra`

### 8. `src/noise_*.py` — Bab 21 (Reduksi Derau)
- `noise_mean.py`: `mean_filter(citra, window=3) -> Citra`
- `noise_median.py`: `median_filter(citra, window=3) -> Citra`
- `noise_midpoint.py`: `midpoint_filter(citra, window=3) -> Citra`
- `noise_gaussian.py`: `gaussian_kernel(size=3, sigma=1.0) -> list`, `gaussian_filter(citra, size=3, sigma=1.0) -> Citra` (mendukung ukuran ganjil termasuk `5x5` dan `7x7`)

### 9. `src/op_kompresi.py` — Kompresi Citra & Metrik Kualitas
- `kompresi_huffman(citra, bit_per_piksel=8) -> dict`: Kompresi lossless Huffman (tabel kode, bitstream, citra hasil dekode, rasio, RMS, PSNR).
- `kompresi_rle(citra, bit_per_piksel=8) -> dict`: Run-Length Encoding lossless.
- `kompresi_rle_huffman(citra, bit_per_piksel=8) -> dict`: Gabungan RLE + Huffman lossless.
- `kompresi_kuantisasi(citra, jumlah_kelompok=4, bit_awal=8) -> dict`: Kuantisasi uniform lossy.
- `hitung_rms(citra_asli, citra_kompresi) -> float`, `hitung_psnr(citra_asli, citra_kompresi, sinyal_maks=255) -> float`, `hitung_rasio_kompresi(ukuran_asli, ukuran_kompresi) -> float`.

### 10. `src/op_enhancement.py` — Bab 22 (Image Enhancement Multi-Tahap)
- `enhance_blur_kontras(citra, alpha=1.0) -> Citra`: Histogram Equalization + Sharpening 9 titik.
- `enhance_noise_kuat(citra, size=7, sigma=2.0) -> Citra`: Gaussian smoothing `7x7` dengan `sigma=2.0`.
- `enhance_gelap_rgb(citra, alpha=0.5) -> Citra`: Histogram Equalization per kanal RGB + Sharpening 9 titik per kanal (`alpha=0.5`).
- `run_skenario_batch(img_dir=None) -> dict`: Menjalankan ketiga skenario pada berkas di `img/` (dengan *fallback* sintetis deterministik bila berkas belum tersedia).

### 11. `src/op_thresholding.py` — Bab 23 (Thresholding Global & Adaptif)
- `histogram_analysis_threshold(citra) -> tuple[int, Citra]`
- `otsu_threshold(citra) -> tuple[int, Citra]`
- `adaptive_mean_threshold(citra, block_size=11, c=2.0) -> Citra` (teroptimasi *integral image*)
- `adaptive_gaussian_threshold(citra, block_size=11, c=2.0) -> Citra` (teroptimasi *separable 1D*)
- `bandingkan_metode_thresholding(citra, manual_t=128, block_size=11, c=2.0) -> list[dict]`

---

## Pemetaan NumPy → Manual

| NumPy / SciPy | Pendekatan Manual |
|---|---|
| `np.array(img)` | `dari_pil(img)` → `Citra` |
| `np.clip(val, 0, 255)` | fungsi `klem(val)` |
| `np.pad(..., mode='reflect')` | `buat_padding_pantul()` dengan `indeks_pantul()` |
| `np.sum(patch * kernel)` | loop `korelasi_kanal()` |
| `np.histogram(channel, bins=256)` | loop `compute_histogram()` |
| `np.cumsum(hist)` | loop kumulatif manual |
| `np.floor(...)` | `math.floor(...)` |
| `np.rint(val)` | `round(val)` (half-to-even) |
| `np.median(patch)` | `sorted(vals)[tengah]` |
| `np.rot90(arr, k=-1)` | loop `rotate_90_cw()` |
| `np.rot90(arr, k=2)` | loop `rotate_180_cw()` |
| `np.meshgrid(...)` | nested loop `rotate_free()` |
| `np.exp(...)` | `math.exp(...)` |
| `np.sqrt(...)` | `math.sqrt(...)` |
| `np.dot(rgb, [0.299,...])` | loop float `0.299*R + 0.587*G + 0.114*B` |
| `Image.fromarray(arr)` | `ke_pil(citra)` menggunakan `putpixel` |

---

## Deviasi dari Versi NumPy & Temuan (Findings)

1. **Smoothing "25 titik (5x5)"**: Versi manual memakai mask **5x5 penuh** dengan bobot `1/25` sesuai materi PDF (memperbaiki bug versi numpy yang memakai mask plus 5-titik).
2. **Operasi Bingkai dengan ukuran/mode berbeda**: Versi manual memotong ke area bersama (`min lebar`, `min tinggi`, dari pojok kiri-atas) dan mengonversi grayscale ke RGB jika perlu agar tidak crash `ValueError`.
3. **Isotropik K2 di PDF**: PDF menulis `K2 = 177`, tetapi perhitungan manual dengan formula `−(A + √2·B + C)` dari matriks `5×5` menghasilkan `≈ −174.85 → |K2| ≈ 175`. Implementasi mengikuti formula yang benar; uji menggunakan toleransi `±3`.
4. **Formula ekualisasi PDF (teks vs tabel)**: Teks PDF menggunakan `round(Ci × (2^k − 1) / N)` yang menghasilkan hasil berbeda dari tabel PDF hlm. 24. Implementasi mengikuti tabel (`floor(Ci × max_level / N + 1e-9)`).
5. **Rotasi bebas dan piksel di luar batas**: Piksel tujuan yang sumbernya di luar batas citra dibiarkan hitam (`0`), konsisten dengan `np.zeros`.
6. **Median di `noise_*.py` vs `op_neighborhood.py`**: Keduanya menggunakan `sorted()` + nilai tengah. Versi `op_neighborhood.py` menampilkan progres untuk citra besar.

---

## Verifikasi & Larangan yang Dipenuhi

- **Suite Pengujian**: `python tests/uji_materi.py` — **165 LULUS, 0 GAGAL dari 165 uji**.
- **Kompilasi & Impor**:
  ```powershell
  python -m py_compile src/utils.py src/__init__.py tests/uji_materi.py
  python -c "import src; print(len(src.__all__))"
  ```
- **Larangan Dependensi**: Tidak ada `import numpy`, `import cv2`, `import scipy`, atau fungsi PIL terlarang (`PIL.ImageOps`, `Image.filter`, `Image.fromarray`, `np.asarray`, dst.) di dalam folder `src/`.
