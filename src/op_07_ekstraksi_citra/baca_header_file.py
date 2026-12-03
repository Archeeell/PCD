"""
Pembacaan Header Metadata File Citra (BMP, PNG, JPG) Tanpa Library.

Konsep materi Pengolahan Citra (Idhawati Hestiningsih):
    Setiap file citra menyimpan header berisi informasi lebar, tinggi,
    kedalaman bit, kompresi, serta offset tempat data piksel dimulai.
    Pembacaan dilakukan langsung pada byte biner menggunakan modul standar `struct`.
"""

import os
import struct


def ekstrak_header_file(filepath):
    """
    Membaca metadata header langsung dari byte biner file BMP, PNG, atau JPG/JPEG.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File tidak ditemukan: {filepath}")

    ukuran_file = os.path.getsize(filepath)
    ekstensi = os.path.splitext(filepath)[1].lower()

    with open(filepath, "rb") as f:
        head = f.read(64)

    # 1. Windows Bitmap (.BMP) — magic bytes: b'BM'
    if head[:2] == b"BM" and len(head) >= 38:
        file_size, _, _, offset = struct.unpack("<IHHI", head[2:14])
        lebar, tinggi, planes, bpp, kompresi, img_size = struct.unpack("<iiHHII", head[18:38])
        tinggi_abs = abs(tinggi)
        is_top_down = tinggi < 0
        channel = bpp // 8 if bpp >= 8 else 1
        return {
            "tipe_file": "Windows Bitmap (BMP)",
            "magic_bytes": "BM (0x42 0x4D)",
            "ukuran_file": ukuran_file,
            "lebar": lebar,
            "tinggi": tinggi_abs,
            "resolusi": (lebar, tinggi_abs),
            "bit_depth": bpp,
            "jumlah_channel": channel,
            "kompresi": "Uncompressed (BI_RGB)" if kompresi == 0 else f"Tipe-{kompresi}",
            "offset_piksel": offset,
            "is_top_down": is_top_down,
        }

    # 2. Portable Network Graphics (.PNG) — magic bytes + IHDR chunk pada byte 16
    if head[:8] == b"\x89PNG\r\n\x1a\n" and len(head) >= 26:
        lebar, tinggi, bit_depth, color_type = struct.unpack(">IIBB", head[16:26])
        channel_map = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}
        mode_map = {0: "Grayscale", 2: "RGB", 3: "Indexed/Palette", 4: "Gray+Alpha", 6: "RGBA"}
        channels = channel_map.get(color_type, 1)
        return {
            "tipe_file": "Portable Network Graphics (PNG)",
            "magic_bytes": "89 50 4E 47 0D 0A 1A 0A",
            "ukuran_file": ukuran_file,
            "lebar": lebar,
            "tinggi": tinggi,
            "resolusi": (lebar, tinggi),
            "bit_depth": bit_depth * channels,
            "bit_per_sample": bit_depth,
            "jumlah_channel": channels,
            "mode_warna": mode_map.get(color_type, "Unknown"),
        }

    # 3. JPEG (.JPG / .JPEG) — magic bytes: FF D8, cari marker SOF0..SOF3
    if head[:2] == b"\xff\xd8":
        with open(filepath, "rb") as f:
            f.seek(2)
            lebar = tinggi = channels = 0
            while True:
                marker = f.read(2)
                if len(marker) < 2 or marker[0] != 0xFF:
                    break
                m_type = marker[1]
                while m_type == 0xFF:
                    nxt = f.read(1)
                    if not nxt:
                        break
                    m_type = nxt[0]
                if m_type in (0x00, 0x01) or (0xD0 <= m_type <= 0xD7):
                    continue
                if m_type in (0xC0, 0xC1, 0xC2, 0xC3):
                    f.read(2)  # panjang segmen
                    _, h, w, ch = struct.unpack(">BHHB", f.read(6))
                    lebar, tinggi, channels = w, h, ch
                    break
                elif m_type in (0xD9, 0xDA):
                    break
                else:
                    pj_raw = f.read(2)
                    if len(pj_raw) < 2:
                        break
                    pj_data = struct.unpack(">H", pj_raw)[0]
                    if pj_data < 2:
                        break
                    f.seek(pj_data - 2, os.SEEK_CUR)

        return {
            "tipe_file": "JPEG Image (JPG/JPEG)",
            "magic_bytes": "FF D8 (SOI)",
            "ukuran_file": ukuran_file,
            "lebar": lebar,
            "tinggi": tinggi,
            "resolusi": (lebar, tinggi),
            "bit_depth": 8 * channels if channels else 24,
            "jumlah_channel": channels if channels else 3,
            "mode_warna": "Grayscale" if channels == 1 else "RGB / YCbCr",
        }

    return {
        "tipe_file": f"Ekstensi {ekstensi.upper()}",
        "ukuran_file": ukuran_file,
        "keterangan": "Header format biner tidak dikenali sebagai BMP, PNG, atau JPG standar.",
    }


if __name__ == "__main__":
    import tempfile

    print("=== DEMO PEMBACAAN HEADER FILE CITRA (TANPA LIBRARY) ===")
    repo_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    sampel_jpg = os.path.join(repo_root, "img", "citra_input_gray.jpg")

    if os.path.exists(sampel_jpg):
        meta_jpg = ekstrak_header_file(sampel_jpg)
        print(f"\nHeader file '{os.path.basename(sampel_jpg)}':")
        for k, v in meta_jpg.items():
            print(f"  {k:<18}: {v}")

    # Juga uji baca header BMP minimal yang dibuat sementara (2x2 24-bit)
    tmp_bmp = os.path.join(tempfile.gettempdir(), "demo_header_pcd.bmp")
    try:
        header_file = struct.pack("<2sIHHI", b"BM", 70, 0, 0, 54)
        header_dib = struct.pack("<IIIHHIIIIII", 40, 2, 2, 1, 24, 0, 16, 2835, 2835, 0, 0)
        with open(tmp_bmp, "wb") as f:
            f.write(header_file + header_dib + b"\x00" * 16)
        meta_bmp = ekstrak_header_file(tmp_bmp)
        print("\nHeader BMP sementara (2x2 24-bit):")
        for k, v in meta_bmp.items():
            print(f"  {k:<18}: {v}")
    finally:
        if os.path.exists(tmp_bmp):
            os.remove(tmp_bmp)
