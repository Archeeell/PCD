# Versi Mandiri Pure Python Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Memecah seluruh operasi PCD dari `src/` di branch `Testing` menjadi 32 file Python mandiri (pure Python stdlib, tanpa library eksternal, tanpa import lokal antar-file) pada branch `versi-mandiri`, memperbarui `tests/uji_materi.py`, memverifikasi semuanya lulus, lalu push `versi-mandiri` ke `origin`.

**Architecture:** Setiap sub-operasi ditempatkan di sub-folder kategori (`src/op_01_titik/` s.d. `src/op_08_kompresi/`) dengan representasi matriks 2D grayscale `list[list[int]]` (`0..255`), sementara RGB `list[list[tuple[int, int, int]]]` hanya pada modul warna/file (`konversi_grayscale.py`, `karakteristik_dan_piksel.py`, `buat_citra_dan_bmp.py`). Tiap file memuat docstring rumus materi, implementasi loop eksplisit langkah-demi-langkah, helper minimal inline (`klem`, `cetak_matriks`, padding pantul bila perlu), dan blok `if __name__ == "__main__":` yang dapat dijalankan langsung.

**Tech Stack:** Python 3 (stdlib only: `math`, `struct`, `heapq`, `os`), Git.

**Spec:** `docs/superpowers/specs/2026-12-03-versi-mandiri-design.md`

## Global Constraints

- 100% Python standar: dilarang mengimpor `PIL`, `matplotlib`, `numpy`, `cv2`, `scipy`, atau package pihak ketiga.
- Dilarang mengimpor modul lokal antar-file di dalam `src/` (`utils.py` dihapus di branch `versi-mandiri`).
- Setiap file operasi wajib dapat dijalankan langsung via `python src/op_XX_*/nama_file.py` dari root repo maupun dari folder mana pun.
- Operasi umum menerima/mengembalikan matriks 2D grayscale `list[list[int]]` (`0..255`).
- Branch `Testing` dan `main` tidak diubah; seluruh pekerjaan berlangsung di `versi-mandiri`.

## Review Focus

- **Dimensi tidak valid / matriks kosong (`[]` atau `[[]]`):** Operasi geometri (`crop_image` dengan `xr <= xl` / `yb <= yt` atau keluar batas, `scale_image` dengan `sh <= 0` / `sv <= 0`) dan neighborhood/thresholding (ukuran jendela/blok genap atau `< 3`) harus menolak input tidak valid dengan `ValueError`.
- **Citra konstan / 1 simbol unik:** `ekualisasi_histogram` pada citra semua bernilai sama, `huffman` pada 1 simbol unik (kode `"0"`), dan `threshold_otsu` pada citra seragam tidak boleh division-by-zero atau crash.
- **Overflow / underflow & tipe integer 0..255:** `brightness`, `contrast`, `blending`, `smoothing`, `sharpening`, `emboss` harus tetap mengunci keluaran pada `0..255` integer valid.
- **Perbedaan dimensi pada operasi bingkai (`blending`, `deteksi_gerakan`, `operasi_logika`):** jika matriks A dan B berbeda ukuran, potong otomatis ke area bersama (`min_tinggi x min_lebar`) atau tolak konsisten—gunakan potong ke area bersama seperti perilaku `Testing` agar aman.
- **BMP 8-bit dengan palette & padding baris kelipatan 4 byte:** `simpan_bmp_manual` dan `muat_bmp_manual` harus menangani lebar citra yang bukan kelipatan 4 (misal 6x6 atau 5x5) dengan padding byte yang tepat.

---

### Task 1: Operasi Titik (`src/op_01_titik/`)

**Files:**
- Create: `src/op_01_titik/__init__.py`
- Create: `src/op_01_titik/brightness.py`
- Create: `src/op_01_titik/contrast.py`
- Create: `src/op_01_titik/negasi.py`
- Create: `src/op_01_titik/konversi_grayscale.py`
- Create: `src/op_01_titik/thresholding_tunggal.py`

**Interfaces:**
- Produces:
  - `adjust_brightness(matriks: list[list[int]], c: int) -> list[list[int]]`
  - `adjust_contrast(matriks: list[list[int]], factor: float, pivot: int = 128) -> list[list[int]]`
  - `negate(matriks: list[list[int]]) -> list[list[int]]`
  - `rgb_ke_grayscale(citra_rgb: list[list[tuple[int, int, int]]]) -> list[list[int]]`
  - `grayscale_ke_rgb(matriks: list[list[int]]) -> list[list[tuple[int, int, int]]]`
  - `apply_threshold(matriks: list[list[int]], threshold_val: int) -> list[list[int]]`

- [ ] **Step 1:** Buat `src/op_01_titik/__init__.py` kosong dan 5 modul operasi titik dengan rumus materi, helper `klem`/`cetak_matriks` inline, serta blok `__main__`.
- [ ] **Step 2:** Jalankan setiap file langsung (`python src/op_01_titik/<file>.py`) dan pastikan exit code 0 dengan output matriks input vs output tercetak jelas.

---

### Task 2: Operasi Geometri (`src/op_02_geometri/`)

**Files:**
- Create: `src/op_02_geometri/__init__.py`
- Create: `src/op_02_geometri/flipping.py`
- Create: `src/op_02_geometri/rotating.py`
- Create: `src/op_02_geometri/cropping.py`
- Create: `src/op_02_geometri/scaling.py`

**Interfaces:**
- Produces:
  - `flip_horizontal(matriks: list[list[int]]) -> list[list[int]]`
  - `flip_vertical(matriks: list[list[int]]) -> list[list[int]]`
  - `flip_combined(matriks: list[list[int]]) -> list[list[int]]`
  - `rotate_90_cw(matriks: list[list[int]]) -> list[list[int]]`
  - `rotate_180_cw(matriks: list[list[int]]) -> list[list[int]]`
  - `rotate_free(matriks: list[list[int]], angle_degrees: float) -> list[list[int]]`
  - `crop_image(matriks: list[list[int]], xl: int, yt: int, xr: int, yb: int) -> list[list[int]]` (validasi batas -> `ValueError` bila tidak valid)
  - `scale_image(matriks: list[list[int]], sh: float, sv: float) -> list[list[int]]` (validasi `sh > 0 and sv > 0` -> `ValueError` bila tidak valid)

- [ ] **Step 1:** Buat `src/op_02_geometri/__init__.py` kosong dan 4 modul geometri dengan rumus materi eksplisit.
- [ ] **Step 2:** Jalankan setiap file langsung (`python src/op_02_geometri/<file>.py`) dan cek hasil rotasi, flip, crop, scale pada matriks uji 3x2 / 5x5.

---

### Task 3: Operasi Berbasis Bingkai (`src/op_03_bingkai/`)

**Files:**
- Create: `src/op_03_bingkai/__init__.py`
- Create: `src/op_03_bingkai/blending.py`
- Create: `src/op_03_bingkai/deteksi_gerakan.py`
- Create: `src/op_03_bingkai/operasi_logika.py`

**Interfaces:**
- Produces:
  - `blend_images(matriks_a: list[list[int]], matriks_b: list[list[int]], wa: float, wb: float) -> list[list[int]]`
  - `detect_motion(matriks_a: list[list[int]], matriks_b: list[list[int]]) -> list[list[int]]`
  - `logic_and(matriks_a, matriks_b) -> list[list[int]]`, `logic_or(...)`, `logic_xor(...)`, `logic_sub(...)`, `logic_not(matriks_a)` (ambang biner `>= 128` -> `0/255`; jika ukuran A & B beda, potong ke `min(h) x min(w)`).

- [ ] **Step 1:** Buat `src/op_03_bingkai/__init__.py` kosong dan 3 modul bingkai.
- [ ] **Step 2:** Jalankan langsung masing-masing file dan pastikan tabel kebenaran logika serta blending/motion tercetak benar.

---

### Task 4: Operasi Global (`src/op_04_global/`)

**Files:**
- Create: `src/op_04_global/__init__.py`
- Create: `src/op_04_global/histogram.py`
- Create: `src/op_04_global/ekualisasi_histogram.py`

**Interfaces:**
- Produces:
  - `hitung_histogram(matriks: list[list[int]], max_level: int = 255) -> list[int]`
  - `histogram_equalization(matriks: list[list[int]], max_level: int = 255) -> list[list[int]]`

- [ ] **Step 1:** Buat `src/op_04_global/__init__.py` kosong dan 2 modul global; tangani aman citra kosong (`total == 0`) dan citra konstan.
- [ ] **Step 2:** Jalankan langsung dan pastikan contoh PDF 1x12 (`2 4 3 1 3 6 4 3 1 0 3 2`, `max_level=6`) menghasilkan `[2, 5, 4, 1, 4, 6, 5, 4, 1, 0, 4, 2]`.

---

### Task 5: Operasi Bertetangga & Reduksi Noise (`src/op_05_bertetangga/`)

**Files:**
- Create: `src/op_05_bertetangga/__init__.py`
- Create: `src/op_05_bertetangga/deteksi_tepi.py`
- Create: `src/op_05_bertetangga/smoothing.py`
- Create: `src/op_05_bertetangga/sharpening.py`
- Create: `src/op_05_bertetangga/emboss.py`
- Create: `src/op_05_bertetangga/noise_mean.py`
- Create: `src/op_05_bertetangga/noise_median.py`
- Create: `src/op_05_bertetangga/noise_midpoint.py`
- Create: `src/op_05_bertetangga/noise_gaussian.py`

**Interfaces:**
- Produces:
  - `deteksi_tepi.py`: `GRADIENTS`, `LAPLACIANS`, `hitung_komponen_gradien(matriks, operator)` -> `(gx_float, gy_float)`, `gabung_gradien(gx, gy, method)` -> `list[list[float]]`, `edge_detection(matriks, operator="Sobel", combination=4)` -> `list[list[int]]` (0..255)
  - `smoothing.py`: `smoothing(matriks, neighborhood=3)` -> `list[list[int]]` (round + klem `0..255`)
  - `sharpening.py`: `sharpening(matriks, alpha=1.0, neighborhood=5)` -> `list[list[int]]` (round + klem `0..255`)
  - `emboss.py`: `emboss_response(matriks, beta=2, direction="Dari arah kiri")` -> `list[list[float]]`, `emboss(matriks, beta=2, direction="Dari arah kiri")` -> `list[list[int]]` (`round(128 + resp)` klem `0..255`)
  - `noise_mean.py`: `mean_filter(matriks, window=3)` -> `list[list[int]]` (validasi ganjil `>= 1`)
  - `noise_median.py`: `median_filter(matriks, window=3)` -> `list[list[int]]` (validasi ganjil `>= 1`)
  - `noise_midpoint.py`: `midpoint_filter(matriks, window=3)` -> `list[list[int]]` (validasi ganjil `>= 1`)
  - `noise_gaussian.py`: `gaussian_kernel(size=3, sigma=1.0)` -> `list[list[float]]`, `gaussian_filter(matriks, size=3, sigma=1.0)` -> `list[list[int]]`

- [ ] **Step 1:** Buat 8 modul operasi bertetangga dan `__init__.py` kosong; tiap file menulis padding pantul dan korelasi secara eksplisit di dalam file itu sendiri.
- [ ] **Step 2:** Jalankan langsung masing-masing file dengan `DATA_5X5` PDF hal. 28 dan verifikasi angka tengah `(2, 2)` sesuai materi.

---

### Task 6: Operasi Thresholding Lanjutan (`src/op_06_thresholding/`)

**Files:**
- Create: `src/op_06_thresholding/__init__.py`
- Create: `src/op_06_thresholding/threshold_histogram.py`
- Create: `src/op_06_thresholding/threshold_otsu.py`
- Create: `src/op_06_thresholding/threshold_adaptive_mean.py`
- Create: `src/op_06_thresholding/threshold_adaptive_gaussian.py`

**Interfaces:**
- Produces:
  - `histogram_analysis_threshold(matriks) -> tuple[list[list[int]], int]`
  - `otsu_threshold(matriks) -> tuple[list[list[int]], int]` (tangani citra seragam -> return matriks nol + threshold aman)
  - `adaptive_mean_threshold(matriks, block_size=11, c=2.0) -> list[list[int]]` (`block_size` ganjil `>= 3`, kalau tidak `ValueError`)
  - `adaptive_gaussian_threshold(matriks, block_size=11, c=2.0) -> list[list[int]]` (pembangkitan kernel Gaussian & korelasi inline)

- [ ] **Step 1:** Buat `src/op_06_thresholding/__init__.py` kosong dan 4 modul thresholding grayscale.
- [ ] **Step 2:** Jalankan langsung tiap file dengan `DATA_5X5` dan bimodal 4x4.

---

### Task 7: Karakteristik, Ekstraksi & BMP Manual (`src/op_07_ekstraksi_citra/`)

**Files:**
- Create: `src/op_07_ekstraksi_citra/__init__.py`
- Create: `src/op_07_ekstraksi_citra/karakteristik_dan_piksel.py`
- Create: `src/op_07_ekstraksi_citra/baca_header_file.py`
- Create: `src/op_07_ekstraksi_citra/buat_citra_dan_bmp.py`

**Interfaces:**
- Produces:
  - `karakteristik_dan_piksel.py`: `ekstrak_karakteristik(matriks)`, `get_pixel(matriks, x, y)`, `set_pixel(matriks, x, y, nilai)` (deteksi otomatis mode `'L'` vs `'RGB'` dari elemen matriks `int` vs `tuple`)
  - `baca_header_file.py`: `ekstrak_header_file(filepath) -> dict` (BMP, PNG, JPG via `struct`)
  - `buat_citra_dan_bmp.py`: `buat_citra_baru(lebar, tinggi, mode="RGB", pola="kosong", nilai=0, **kwargs)`, `simpan_bmp_manual(matriks, filepath)`, `muat_bmp_manual(filepath) -> tuple[list[list[...]], dict]`

- [ ] **Step 1:** Buat `src/op_07_ekstraksi_citra/__init__.py` kosong dan 3 modul ekstraksi citra.
- [ ] **Step 2:** Jalankan langsung tiap file (gunakan `img/citra_input_gray.jpg` atau file `.bmp` sementara di `tempfile` untuk demo baca header & roundtrip BMP).

---

### Task 8: Pemampatan Citra (`src/op_08_kompresi/`)

**Files:**
- Create: `src/op_08_kompresi/__init__.py`
- Create: `src/op_08_kompresi/huffman.py`
- Create: `src/op_08_kompresi/rle.py`
- Create: `src/op_08_kompresi/rle_huffman.py`
- Create: `src/op_08_kompresi/kuantisasi.py`

**Interfaces:**
- Produces:
  - `huffman.py`: `bangun_pohon_huffman`, `bangun_tabel_kode_huffman`, `huffman_encode_data`, `huffman_decode_data`, `kompresi_huffman(matriks, bit_per_piksel=8)` + `hitung_rms`, `hitung_psnr`, `hitung_rasio_kompresi`
  - `rle.py`: `rle_encode_data`, `rle_decode_data`, `kompresi_rle(matriks, bit_per_piksel=8)` + metrik inline
  - `rle_huffman.py`: `kompresi_rle_huffman(matriks, bit_per_piksel=8)` + metrik inline
  - `kuantisasi.py`: `kompresi_kuantisasi(matriks, jumlah_kelompok=4, bit_awal=8)` + metrik inline

- [ ] **Step 1:** Buat `src/op_08_kompresi/__init__.py` kosong dan 4 modul kompresi murni grayscale (`list[list[int]]`).
- [ ] **Step 2:** Jalankan langsung tiap file dengan contoh PDF hlm. 35-40.

---

### Task 9: Bersihkan `src/` Lama, Perbarui `tests/uji_materi.py`, Verifikasi & Push

**Files:**
- Delete (hanya di `versi-mandiri`): `src/utils.py`, `src/op_titik.py`, `src/op_geometri.py`, `src/op_bingkai.py`, `src/op_global.py`, `src/op_neighborhood.py`, `src/op_thresholding.py`, `src/op_ekstraksi.py`, `src/op_kompresi.py`, `src/noise_mean.py`, `src/noise_median.py`, `src/noise_midpoint.py`, `src/noise_gaussian.py`
- Modify: `tests/uji_materi.py`

- [ ] **Step 1:** Perbarui `tests/uji_materi.py` agar mengimpor semua fungsi dari `src.op_01_titik.*` s.d. `src.op_08_kompresi.*`, tambahkan tes edge case dari Review Focus (input tidak valid `ValueError`, citra konstan, ukuran A/B berbeda, roundtrip BMP dengan padding non-kelipatan-4).
- [ ] **Step 2:** Hapus file-file lama di `src/` pada branch `versi-mandiri`.
- [ ] **Step 3:** Jalankan `python tests/uji_materi.py` -> pastikan 0 gagal.
- [ ] **Step 4:** Jalankan seluruh 32 file mandiri di `src/op_01_titik/` s.d. `src/op_08_kompresi/` satu per satu via loop PowerShell untuk memastikan setiap file standalone berjalan tanpa error dan tanpa import modul lokal/library luar.
- [ ] **Step 5:** Commit di branch `versi-mandiri` dan push ke remote: `git push -u origin versi-mandiri`.
