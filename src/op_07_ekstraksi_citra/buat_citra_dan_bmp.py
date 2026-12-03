"""
Pembuatan Citra Digital & Binary Writer/Reader Format .BMP Murni (Tanpa Library).

Materi Pengolahan Citra (Idhawati Hestiningsih):
    - Citra digital dibentuk sebagai matriks piksel 2D ('L' atau 'RGB').
    - File Windows Bitmap (.bmp) terdiri dari:
        1. File Header (14 byte): magic 'BM', ukuran file, offset piksel (54).
        2. DIB Header BITMAPINFOHEADER (40 byte): lebar, tinggi, bit per piksel (24-bit).
        3. Data piksel disusun bottom-up (baris bawah ke atas) dengan urutan BGR
           serta padding agar panjang setiap baris kelipatan 4 byte.
"""

import math
import os
import struct


def _klem(nilai):
    """Batasi nilai integer ke rentang [0, 255]."""
    if nilai < 0:
        return 0
    if nilai > 255:
        return 255
    return int(nilai)


def buat_citra_baru(lebar, tinggi, mode="RGB", pola="kosong", nilai=0, **kwargs):
    """
    Membuat matriks citra baru dari dasar:
    - mode='L'   -> list[list[int]]
    - mode='RGB' -> list[list[tuple[int, int, int]]]
    - pola       -> 'kosong' | 'gradien' | 'catur' | 'garis' | 'lingkaran'
    """
    if mode not in ("L", "RGB"):
        raise ValueError("Mode citra harus 'L' atau 'RGB'.")

    if mode == "L":
        latar = _klem(nilai) if isinstance(nilai, (int, float)) else _klem(nilai[0])
        citra = [[latar] * lebar for _ in range(tinggi)]
    else:
        if isinstance(nilai, (int, float)):
            v = _klem(nilai)
            latar_rgb = (v, v, v)
        else:
            latar_rgb = (_klem(nilai[0]), _klem(nilai[1]), _klem(nilai[2]))
        citra = [[latar_rgb] * lebar for _ in range(tinggi)]

    if pola in ("kosong", "polos"):
        return citra

    if pola == "gradien":
        for y in range(tinggi):
            for x in range(lebar):
                rasio = x / max(1, lebar - 1)
                if mode == "L":
                    citra[y][x] = int(rasio * 255)
                else:
                    r = int(rasio * 255)
                    g = int((y / max(1, tinggi - 1)) * 255)
                    b = int((1.0 - rasio) * 255)
                    citra[y][x] = (r, g, b)

    elif pola in ("catur", "checkerboard"):
        ukuran_kotak = kwargs.get("ukuran_kotak", max(2, min(lebar, tinggi) // 8))
        warna1 = kwargs.get("warna1", 255 if mode == "L" else (255, 255, 255))
        warna2 = kwargs.get("warna2", 0 if mode == "L" else (0, 0, 0))
        for y in range(tinggi):
            for x in range(lebar):
                kotak_x = (x // ukuran_kotak) % 2
                kotak_y = (y // ukuran_kotak) % 2
                citra[y][x] = warna1 if (kotak_x ^ kotak_y) == 0 else warna2

    elif pola == "garis":
        lebar_garis = kwargs.get("lebar_garis", max(1, min(lebar, tinggi) // 16))
        warna_garis = kwargs.get("warna_garis", 255 if mode == "L" else (255, 215, 0))
        for y in range(tinggi):
            for x in range(lebar):
                if (x // lebar_garis) % 2 == 0:
                    citra[y][x] = warna_garis

    elif pola == "lingkaran":
        cx = lebar / 2.0
        cy = tinggi / 2.0
        radius = kwargs.get("radius", min(lebar, tinggi) * 0.35)
        warna_lingkaran = kwargs.get("warna_lingkaran", 255 if mode == "L" else (230, 50, 50))
        for y in range(tinggi):
            for x in range(lebar):
                if math.sqrt((x - cx) ** 2 + (y - cy) ** 2) <= radius:
                    citra[y][x] = warna_lingkaran

    return citra


def simpan_bmp_manual(matriks, filepath):
    """
    Menyimpan matriks citra ('L' atau 'RGB') ke file .BMP 24-bit uncompressed
    menggunakan penulisan byte biner manual (struct.pack).
    """
    if not matriks or not matriks[0]:
        raise ValueError("Matriks citra tidak boleh kosong.")

    tinggi = len(matriks)
    lebar = len(matriks[0])
    is_rgb = isinstance(matriks[0][0], (tuple, list))

    bytes_per_row = lebar * 3
    padding_size = (4 - (bytes_per_row % 4)) % 4
    image_size = (bytes_per_row + padding_size) * tinggi
    file_size = 54 + image_size

    file_header = struct.pack("<2sIHHI", b"BM", file_size, 0, 0, 54)
    info_header = struct.pack(
        "<IIIHHIIIIII",
        40, lebar, tinggi, 1, 24, 0, image_size, 2835, 2835, 0, 0
    )

    pixel_data = bytearray()
    padding_bytes = b"\x00" * padding_size

    # BMP menyimpan baris secara bottom-up (dari y = tinggi-1 sampai 0) dan kanal BGR
    for y in range(tinggi - 1, -1, -1):
        for x in range(lebar):
            if is_rgb:
                r, g, b = matriks[y][x]
            else:
                r = g = b = matriks[y][x]
            pixel_data.extend(bytes([_klem(b), _klem(g), _klem(r)]))
        pixel_data.extend(padding_bytes)

    with open(filepath, "wb") as f:
        f.write(file_header)
        f.write(info_header)
        f.write(pixel_data)


def muat_bmp_manual(filepath):
    """
    Membaca file .BMP uncompressed (24-bit atau 8-bit) langsung ke matriks citra
    beserta dictionary metadata header tanpa library eksternal.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File tidak ditemukan: {filepath}")

    ukuran_file = os.path.getsize(filepath)
    with open(filepath, "rb") as f:
        head = f.read(54)
        if len(head) < 38 or head[:2] != b"BM":
            raise ValueError(f"File bukan format BMP valid: {filepath}")

        _, _, _, offset = struct.unpack("<IHHI", head[2:14])
        bi_size = struct.unpack("<I", head[14:18])[0]
        lebar, tinggi_raw, _, bpp, kompresi, _ = struct.unpack("<iiHHII", head[18:38])
        tinggi = abs(tinggi_raw)
        is_top_down = tinggi_raw < 0

        if kompresi != 0:
            raise NotImplementedError(f"Hanya BMP tidak terkompresi (BI_RGB=0) yang didukung (ditemukan: {kompresi}).")
        if bpp not in (24, 8):
            raise NotImplementedError(f"Hanya BMP 24-bit dan 8-bit yang didukung (ditemukan: {bpp}-bit).")

        metadata = {
            "tipe_file": "Windows Bitmap (BMP)",
            "ukuran_file": ukuran_file,
            "lebar": lebar,
            "tinggi": tinggi,
            "resolusi": (lebar, tinggi),
            "bit_depth": bpp,
            "kompresi": "Uncompressed (BI_RGB)" if kompresi == 0 else f"Tipe-{kompresi}",
            "offset_piksel": offset,
            "is_top_down": is_top_down,
        }

        baris_range = range(tinggi) if is_top_down else range(tinggi - 1, -1, -1)

        if bpp == 24:
            f.seek(offset)
            bytes_per_row = lebar * 3
            padding = (4 - (bytes_per_row % 4)) % 4
            citra = [[(0, 0, 0)] * lebar for _ in range(tinggi)]
            for y in baris_range:
                row = f.read(bytes_per_row)
                f.read(padding)
                for x in range(lebar):
                    b = row[x * 3]
                    g = row[x * 3 + 1]
                    r = row[x * 3 + 2]
                    citra[y][x] = (r, g, b)
            return citra, metadata

        # 8-bit BMP (tabel warna dimulai tepat setelah File Header 14 byte + DIB header bi_size)
        pal_start = 14 + bi_size
        palette = None
        if offset > pal_start:
            f.seek(pal_start)
            num_colors = min(256, (offset - pal_start) // 4)
            raw_pal = f.read(num_colors * 4)
            palette = [(raw_pal[i * 4 + 2], raw_pal[i * 4 + 1], raw_pal[i * 4]) for i in range(num_colors)]

        f.seek(offset)
        padding = (4 - (lebar % 4)) % 4
        is_color_palette = bool(palette and any(r != g or g != b for r, g, b in palette))

        if is_color_palette:
            citra = [[(0, 0, 0)] * lebar for _ in range(tinggi)]
            for y in baris_range:
                row = f.read(lebar)
                f.read(padding)
                for x in range(lebar):
                    idx = row[x]
                    citra[y][x] = palette[idx] if idx < len(palette) else (idx, idx, idx)
        else:
            citra = [[0] * lebar for _ in range(tinggi)]
            for y in baris_range:
                row = f.read(lebar)
                f.read(padding)
                for x in range(lebar):
                    idx = row[x]
                    citra[y][x] = palette[idx][0] if (palette and idx < len(palette)) else idx

        return citra, metadata


if __name__ == "__main__":
    import tempfile

    print("=== DEMO PEMBUATAN CITRA & ROUNDTRIP .BMP MANUAL ===")
    pola_catur = buat_citra_baru(5, 5, mode="RGB", pola="catur", ukuran_kotak=2,
                                 warna1=(255, 0, 0), warna2=(0, 255, 0))
    print("Matriks RGB 5x5 (baris 0):", pola_catur[0])

    tmp_bmp = os.path.join(tempfile.gettempdir(), "demo_manual_pcd.bmp")
    try:
        simpan_bmp_manual(pola_catur, tmp_bmp)
        citra_muat, meta = muat_bmp_manual(tmp_bmp)
        print(f"Tersimpan & dimuat ulang: {meta['lebar']}x{meta['tinggi']}, {meta['bit_depth']}-bit")
        print("Identik piksel demi piksel?:", citra_muat == pola_catur)
    finally:
        if os.path.exists(tmp_bmp):
            os.remove(tmp_bmp)
