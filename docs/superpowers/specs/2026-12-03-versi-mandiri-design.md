# Desain Refaktorisasi PCD: Versi Mandiri Pure Python (Tanpa Library)

## 1. Tujuan & Latar Belakang
Membuat versi baru kode program tugas kuliah Pengolahan Citra Digital (PCD) pada branch Git baru (`versi-mandiri`) yang dibuat langsung dari kondisi terbaru branch `Testing` (commit `c87ce70` — `op compression`).

Versi ini ditujukan untuk kebutuhan pembelajaran dan pengumpulan tugas kampus agar setiap operasi pengolahan citra:
- Mudah dibaca dan dipelajari secara terpisah (satu operasi = satu file).
- Menjelaskan alur kerja, rumus matematis, dan langkah perhitungan secara eksplisit tanpa memanggil fungsi pembantu tersembunyi atau library eksternal (`PIL`, `matplotlib`, `numpy`, `cv2`, `scipy`).
- Konsisten dengan acuan materi kuliah Pengolahan Citra (Idhawati Hestiningsih) di `C:\Users\Archell\Downloads\Pengolahan Citra (1).md` hingga bab terakhir yang diminta, yaitu **Pemampatan Citra (Image Compression)**.

---

## 2. Ruang Lingkup (Goals, Non-Goals, Anti-Goals)

### Goals
1. Membuat branch baru `versi-mandiri` langsung dari tip branch `Testing` (`c87ce70 op compression`), tanpa mengubah `Testing` atau `main`.
2. Memecah seluruh operasi yang ada di `src/` pada `Testing` ke dalam folder per kategori dan file mandiri per sub-operasi (berhenti di materi Pemampatan Citra).
3. Setiap file 100% mandiri (*self-contained*): hanya boleh memakai pustaka standar Python (`math`, `struct`, `heapq`, `os`), tanpa `import` ke modul lokal lain (`utils.py`, dll.) dan tanpa library pihak ketiga (`PIL`, `matplotlib`, `numpy`, dll.).
4. Alur kerja tiap file ditulis berurutan dan eksplisit dari atas ke bawah: input matriks/data, inisialisasi matriks hasil, perhitungan langkah per langkah dengan loop `for y` / `for x` dan rumus eksplisit, lalu demo/verifikasi pada blok `if __name__ == "__main__":`.
5. Memperbarui `tests/uji_materi.py` agar menguji seluruh modul mandiri baru dan lulus 100%.

### Non-Goals
- Tidak menambahkan materi setelah bab Pemampatan Citra pada `.md` (Segmentasi dan Steganografi/Watermarking tidak dibuat).
- Tidak menyediakan GUI/plotting gambar (`matplotlib`) atau pembacaan format terkompresi via library (`PIL` untuk `.jpg`/`.png`).
- Tidak mempertahankan struktur `src/op_*.py` lama pada branch `versi-mandiri` (branch `main` dan `Testing` tetap menyimpan versi lama).

### Anti-Goals
- Menghindari abstraksi tersembunyi seperti `terapkan_per_kanal()`, `korelasi_kanal()`, atau `buat_padding_pantul()` yang diimpor dari file lain—karena menyembunyikan langkah matematis yang ingin dipelajari.
- Menghindari pemanggilan fungsi library bawaan Python/eksternal yang langsung menyelesaikan operasi citra tanpa memperlihatkan perhitungannya.
- Menghindari duplikasi logika RGB di setiap modul operasi umum (lihat Opsi A pada §4.1).

---

## 3. Pendekatan yang Dipilih

Dua pendekatan dipertimbangkan:
1. **Pendekatan 1 — 100% Mandiri Per File (Zero-Import Lokal) [Dipilih]:** Setiap file operasi berdiri sendiri penuh tanpa import lokal. Helper kecil seperti `klem` atau `cetak_matriks` ditulis langsung di file tersebut. Membuka satu file langsung menampilkan seluruh alur dari input hingga output, dan setiap file dapat dijalankan langsung (`python path/ke/file.py`).
2. **Pendekatan 2 — Algoritma Mandiri + Helper `bmp_io.py`:** Memisahkan I/O `.bmp` dan fungsi cetak ke satu file utilitas lokal. Ditolak karena masih menimbulkan ketergantungan antar-file lokal saat dijalankan atau dikumpulkan terpisah.

---

## 4. Arsitektur & Struktur File

### 4.1 Konvensi Representasi Citra (Opsi A — Disetujui User)
- **Fokus Grayscale (`list[list[int]]`):** Seluruh modul operasi umum (`op_01_titik` kecuali `konversi_grayscale`, `op_02_geometri`, `op_03_bingkai`, `op_04_global`, `op_05_bertetangga`, `op_06_thresholding`, `op_08_kompresi`) menerima dan mengembalikan matriks 2D grayscale `list[list[int]]` berukuran `tinggi x lebar` (`matriks[y][x]`, nilai `0..255`).
  - Konsekuensi untuk `tests/uji_materi.py`: pengujian `otsu_threshold` dan `kompresi_*` memakai matriks grayscale (tes khusus multi-kanal RGB pada fungsi tersebut dihapus atau diuji lewat konversi grayscale terlebih dahulu).
- **Dukungan RGB (`list[list[tuple[int, int, int]]]`):** Hanya ada pada modul yang memang membahas warna/struktur kanal/file BMP:
  - `konversi_grayscale.py` (konversi RGB <-> Grayscale)
  - `karakteristik_dan_piksel.py` (ekstraksi karakteristik, `get_pixel`, `set_pixel` untuk `'L'` maupun `'RGB'`)
  - `buat_citra_dan_bmp.py` (pembuatan pola `'L'` / `'RGB'` serta simpan/muat BMP 24-bit & 8-bit)
- **Data uji:** Tiap file menyertakan matriks uji langsung dari materi PDF (mis. `DATA_5X5` PDF hal. 28, data ekualisasi `1x12` hal. 24, matriks RLE `4x6` hal. 38, distribusi Huffman hal. 35, matriks kuantisasi `5x13` hal. 39).

### 4.2 Penamaan Folder & Kontrak Return Bertetangga (Keputusan Builder)
- **Penamaan folder valid Python (*builder call*):** Sub-folder diberi nama `op_01_titik/` s.d. `op_08_kompresi/` (bukan `01_*`) agar tetap terurut rapi di explorer sekaligus bisa diimpor normal di `tests/uji_materi.py` (`from src.op_01_titik.brightness import ...`) tanpa `importlib`. Setiap `src/op_0X_*/` diberi `__init__.py` kosong; file di dalamnya tidak saling mengimpor.
- **Kontrak nilai kembalian `op_05_bertetangga` (*builder call*):**
  - `smoothing.py` dan `sharpening.py`: fungsi utama mengembalikan matriks `int` 0..255 (hasil `round()` lalu clamp `0..255`), dan juga dapat mencetak nilai float mentah/langkah perhitungan di demo. Untuk `uji_materi.py`, pengecekan nilai akhir di titik `(2, 2)` tetap cocok (`154`, `153`, `158`, `190`, `220`).
  - `deteksi_tepi.py`: memisahkan perhitungan komponen gradien `hitung_gradien_roberts/prewitt/sobel/isotropik` (mengembalikan `(gx_float, gy_float)` agar `K1` dan `K2` dapat diinspeksi langsung) serta `deteksi_tepi(...)` (mengembalikan matriks `int` 0..255 ter-clamp setelah kombinasi add/max/mean/magnitude atau Laplacian).
  - `emboss.py`: menyediakan `emboss_response` (mengembalikan matriks `float` mentah agar respons `0` dan `40` di PDF bisa diverifikasi langsung) dan `emboss` (`round(128 + respons)` ter-clamp `0..255`).

### 4.3 Struktur Baku Setiap File Operasi
1. **Docstring modul:** nama operasi, penjelasan konsep, dan rumus matematis sesuai materi PDF.
2. **Fungsi operasi utama:** menerima matriks input (dan parameter), membuat matriks hasil `[[0] * lebar for _ in range(tinggi)]`, menghitung tiap piksel dengan loop `for y` / `for x` eksplisit serta komentar langkah perhitungan.
3. **Helper minimal inline (jika diperlukan):** misal `klem(nilai)`, padding pantul inline (untuk filter spasial), atau `cetak_matriks(judul, matriks)`.
4. **Blok `if __name__ == "__main__":`:** menjalankan contoh kasus dari materi, mencetak langkah/hasil perbandingan input vs output ke terminal.

### 4.4 Pemetaan Lengkap File (`src/`)
1. **`src/op_01_titik/`** (dari `op_titik.py`)
   - `brightness.py` — `adjust_brightness(matriks, c)` (`Ko = Ki + c`, clamp `0..255`)
   - `contrast.py` — `adjust_contrast(matriks, factor, pivot=128)` (`Ko = G * (Ki - P) + P`, clamp & truncate `int`)
   - `negasi.py` — `negate(matriks)` (`Ko = 255 - Ki` + sampel tabel/perubahan piksel)
   - `konversi_grayscale.py` — `rgb_ke_grayscale(citra_rgb)` (`0.299R + 0.587G + 0.114B`) & `grayscale_ke_rgb(matriks)`
   - `thresholding_tunggal.py` — `apply_threshold(matriks, threshold_val)` (`255 if Ki >= t else 0`)

2. **`src/op_02_geometri/`** (dari `op_geometri.py`)
   - `flipping.py` — `flip_horizontal`, `flip_vertical`, `flip_combined`
   - `rotating.py` — `rotate_90_cw`, `rotate_180_cw`, `rotate_free` (CCW inverse mapping + nearest-neighbor)
   - `cropping.py` — `crop_image(matriks, xl, yt, xr, yb)`
   - `scaling.py` — `scale_image(matriks, sh, sv)` (nearest-neighbor)

3. **`src/op_03_bingkai/`** (dari `op_bingkai.py`)
   - `blending.py` — `blend_images(matriks_a, matriks_b, wa, wb)`
   - `deteksi_gerakan.py` — `detect_motion(matriks_a, matriks_b)` (`|A - B|`)
   - `operasi_logika.py` — `logic_and`, `logic_or`, `logic_xor`, `logic_sub`, `logic_not` (biner ambang `>= 128` -> `0/255`)

4. **`src/op_04_global/`** (dari `op_global.py`)
   - `histogram.py` — `hitung_histogram(matriks)` (256 bin manual + tampilan distribusi)
   - `ekualisasi_histogram.py` — `histogram_equalization(matriks, max_level=255)` (histogram -> kumulatif -> LUT -> pemetaan)

5. **`src/op_05_bertetangga/`** (dari `op_neighborhood.py` & `noise_*.py`; `median_filter` digabung di `noise_median.py`)
   - `deteksi_tepi.py` — Roberts, Prewitt, Sobel, Isotropik (kombinasi add/max/mean/magnitude) & Laplacian (5-titik, 9-titik I, 9-titik II) dengan padding pantul inline
   - `smoothing.py` — mask 5-titik (plus), 3x3 (`1/9`), 5x5 (`1/25`)
   - `sharpening.py` — mask 5-titik (`1+4a`, `-a`) dan 9-titik (`1+8a`, `-a`)
   - `emboss.py` — `emboss_response` & `emboss` (arah kiri & kanan atas)
   - `noise_mean.py` — filter Mean `window x window`
   - `noise_median.py` — filter Median `window x window`
   - `noise_midpoint.py` — filter Mid-point `(max + min) / 2`
   - `noise_gaussian.py` — `gaussian_kernel` + `gaussian_filter`

6. **`src/op_06_thresholding/`** (dari `op_thresholding.py`)
   - `threshold_histogram.py` — `histogram_analysis_threshold(matriks)` (CDF ternormalisasi > 0.5)
   - `threshold_otsu.py` — `otsu_threshold(matriks)` (maksimasi `w0 * w1 * (mu0 - mu1)^2`)
   - `threshold_adaptive_mean.py` — `adaptive_mean_threshold(matriks, block_size=11, c=2.0)`
   - `threshold_adaptive_gaussian.py` — `adaptive_gaussian_threshold(matriks, block_size=11, c=2.0)`

7. **`src/op_07_ekstraksi_citra/`** (dari `op_ekstraksi.py`)
   - `karakteristik_dan_piksel.py` — `ekstrak_karakteristik`, `get_pixel`, `set_pixel` (mendukung matriks Grayscale `'L'` maupun RGB `'RGB'`)
   - `baca_header_file.py` — `ekstrak_header_file(filepath)` (parsing biner BMP, PNG, JPG via `struct`)
   - `buat_citra_dan_bmp.py` — `buat_citra_baru`, `simpan_bmp_manual`, `muat_bmp_manual`

8. **`src/op_08_kompresi/`** (dari `op_kompresi.py`)
   - `huffman.py` — pohon Huffman, tabel kode, encode bitstream, decode, RMS/PSNR/rasio
   - `rle.py` — Run-Length Encoding & decoding + metrik
   - `rle_huffman.py` — RLE + Huffman berantai + metrik
   - `kuantisasi.py` — Quantizing Compression (histogram, pengelompokan ~P/n piksel, level baru & rekonstruksi, metrik)

---

## 5. Penanganan Git & Pengujian

### Alur Git (*builder call*)
1. Buat branch baru dari tip `Testing` (`c87ce70`): `git checkout -b versi-mandiri Testing`.
2. Simpan dokumen desain (`docs/superpowers/specs/...`) dan seluruh kode baru di branch `versi-mandiri` (tidak menyentuh `Testing` maupun `main`).
3. Hapus file monolitik lama (`src/op_*.py`, `src/noise_*.py`, `src/utils.py`) hanya di branch `versi-mandiri`.

### Pengujian (`tests/uji_materi.py`)
- `tests/uji_materi.py` diperbarui agar mengimpor fungsi dari `src/op_01_titik/` s.d. `src/op_08_kompresi/`.
- Seluruh skenario uji materi PDF pada `Testing` tetap dipertahankan (kecuali pengujian RGB spesifik pada Otsu & Kompresi yang disesuaikan ke Grayscale sesuai Opsi A), dan harus lulus 100%.
- Setiap file operasi juga diverifikasi dapat dijalankan langsung (`python src/op_XX_*/nama_file.py`) tanpa error dan tanpa library pihak ketiga.
