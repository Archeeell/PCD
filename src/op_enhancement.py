"""Operasi Image Enhancement Multi-Tahap (Bab 22):
Skenario 1 (Blur & Kontras Rendah), Skenario 2 (Noise Kuat),
dan Skenario 3 (Pencahayaan Tidak Merata / Gelap pada Citra RGB).
"""
from pathlib import Path

if __package__ in (None, ""):
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from src.utils import (
        Citra,
        buat_kosong,
        klem,
        load_image,
        display_comparison,
        prompt_int,
        run_standalone,
    )
    from src.op_global import histogram_equalization
    from src.op_neighborhood import sharpening
    from src.noise_gaussian import gaussian_filter
else:
    from .utils import (
        Citra,
        buat_kosong,
        klem,
        load_image,
        display_comparison,
        prompt_int,
        run_standalone,
    )
    from .op_global import histogram_equalization
    from .op_neighborhood import sharpening
    from .noise_gaussian import gaussian_filter


def enhance_blur_kontras(citra: Citra, alpha: float = 1.0) -> Citra:
    """
    Skenario 1 (Blur & Kontras Rendah):
    1. Histogram Equalization untuk meregangkan rentang kontras.
    2. Sharpening 9-titik untuk mempertajam tepi yang buram.
    """
    eq = histogram_equalization(citra)
    kanal_tajam = sharpening(eq, alpha=alpha, neighborhood=9)
    return Citra(eq.lebar, eq.tinggi, eq.mode, kanal_tajam)


def enhance_noise_kuat(citra: Citra, size: int = 7, sigma: float = 2.0) -> Citra:
    """
    Skenario 2 (Noise Kuat):
    Gaussian smoothing (default 7x7, sigma=2.0) untuk mereduksi derau secara halus
    tanpa memperparah artefak noise.
    """
    if size < 3 or size % 2 == 0:
        raise ValueError("Ukuran kernel Gaussian harus bilangan ganjil >= 3.")
    return gaussian_filter(citra, size=size, sigma=sigma)


def enhance_gelap_rgb(citra: Citra, alpha: float = 0.5) -> Citra:
    """
    Skenario 3 (Pencahayaan Tidak Merata / Gelap pada Citra RGB):
    1. Histogram Equalization per kanal RGB.
    2. Sharpening 9-titik per kanal (default alpha=0.5).
    """
    eq = histogram_equalization(citra)
    kanal_tajam = sharpening(eq, alpha=alpha, neighborhood=9)
    return Citra(eq.lebar, eq.tinggi, eq.mode, kanal_tajam)


def _buat_sintetis_blur(lebar: int = 64, tinggi: int = 64) -> Citra:
    """Generator deterministik citra grayscale berkontras rendah dan agak buram."""
    citra = buat_kosong(lebar, tinggi, "L")
    k = citra.kanal[0]
    for y in range(tinggi):
        row = k[y]
        for x in range(lebar):
            val = 95 + ((x + y) % 45)
            if 16 <= x < 48 and 16 <= y < 48:
                val += 15
            row[x] = klem(val)
    return citra


def _buat_sintetis_noise(lebar: int = 64, tinggi: int = 64) -> Citra:
    """Generator deterministik citra grayscale dengan pola derau impuls."""
    citra = buat_kosong(lebar, tinggi, "L")
    k = citra.kanal[0]
    for y in range(tinggi):
        row = k[y]
        for x in range(lebar):
            base = 128 if (x // 16 + y // 16) % 2 == 0 else 80
            # Pola pseudo-noise deterministik
            h = (x * 73856093 ^ y * 19349663) & 0xFF
            if h < 20:
                row[x] = 0
            elif h > 235:
                row[x] = 255
            else:
                row[x] = base
    return citra


def _buat_sintetis_gelap_rgb(lebar: int = 64, tinggi: int = 64) -> Citra:
    """Generator deterministik citra RGB gelap dengan pencahayaan tidak merata."""
    citra = buat_kosong(lebar, tinggi, "RGB")
    r_k, g_k, b_k = citra.kanal[0], citra.kanal[1], citra.kanal[2]
    for y in range(tinggi):
        r_row, g_row, b_row = r_k[y], g_k[y], b_k[y]
        for x in range(lebar):
            gradien = int(20 + 40 * (x / max(1, lebar - 1)))
            r_row[x] = klem(gradien + (y % 20))
            g_row[x] = klem(gradien + ((x + y) % 15))
            b_row[x] = klem(gradien + 10)
    return citra


def run_skenario_batch(img_dir: Path | None = None) -> dict:
    """
    Menjalankan ketiga skenario enhancement pada berkas di `img/` bila tersedia,
    atau menggunakan citra sintetis deterministik sebagai fallback.
    Mengembalikan dict berisi pasangan (input, hasil) untuk tiap skenario.
    """
    if img_dir is None:
        img_dir = Path(__file__).resolve().parent.parent / "img"

    def _muat_atau_fallback(nama_file: str, mode: str, fallback_fn) -> Citra:
        path = img_dir / nama_file
        if path.is_file():
            return load_image(str(path), mode=mode)
        return fallback_fn()

    in_blur = _muat_atau_fallback("gambar_blur.jpg", "L", _buat_sintetis_blur)
    in_noise = _muat_atau_fallback("gambar_noise.jpg", "L", _buat_sintetis_noise)
    in_gelap = _muat_atau_fallback("gambar_gelap.jpg", "RGB", _buat_sintetis_gelap_rgb)

    return {
        "skenario_1_blur_kontras": (in_blur, enhance_blur_kontras(in_blur)),
        "skenario_2_noise_kuat": (in_noise, enhance_noise_kuat(in_noise)),
        "skenario_3_gelap_rgb": (in_gelap, enhance_gelap_rgb(in_gelap)),
    }


def run(original_img: Citra) -> None:
    """Menu interaktif untuk modul Image Enhancement Multi-Tahap (Bab 22)."""
    print("\n--- BAB 22: IMAGE ENHANCEMENT MULTI-TAHAP ---")
    print("1. Skenario 1: Blur & Kontras Rendah (HistEq + Sharpening 9-titik)")
    print("2. Skenario 2: Noise Kuat (Gaussian Smoothing 7x7, sigma=2.0)")
    print("3. Skenario 3: Pencahayaan Gelap RGB (HistEq + Sharpening 9-titik, alpha=0.5)")
    print("4. Jalankan Batch 3 Skenario dari folder img/")

    pilihan = prompt_int("Pilih skenario (1-4): ", 1, 4)
    if pilihan == 1:
        hasil = enhance_blur_kontras(original_img)
        display_comparison(original_img, hasil, "Enhancement: Blur & Kontras Rendah")
    elif pilihan == 2:
        hasil = enhance_noise_kuat(original_img)
        display_comparison(original_img, hasil, "Enhancement: Noise Kuat (Gaussian 7x7)")
    elif pilihan == 3:
        hasil = enhance_gelap_rgb(original_img)
        display_comparison(original_img, hasil, "Enhancement: Gelap RGB")
    else:
        semua = run_skenario_batch()
        for nama, (inp, out) in semua.items():
            display_comparison(inp, out, nama)


if __name__ == "__main__":
    run_standalone(run, mode="RGB")
