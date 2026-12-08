import math

if __package__ in (None, ""):
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from src.utils import (
        Citra,
        buat_kosong,
        klem,
        terapkan_per_kanal,
        run_standalone,
        display_comparison,
        prompt_int,
        prompt_float,
    )
else:
    from .utils import (
        Citra,
        buat_kosong,
        klem,
        terapkan_per_kanal,
        run_standalone,
        display_comparison,
        prompt_int,
        prompt_float,
    )


def _mean_clustering_kanal(kanal, lebar: int, tinggi: int, n_cluster: int):
    """Segmentasi satu kanal 2D menggunakan metode Mean Clustering."""
    min_val = min(min(row) for row in kanal)
    max_val = max(max(row) for row in kanal)

    if min_val == max_val:
        return [row[:] for row in kanal]

    lebar_interval = (max_val - min_val) / n_cluster
    pusat = [min_val + (i + 0.5) * lebar_interval for i in range(n_cluster)]

    jumlah_piksel = [0] * n_cluster
    total_nilai = [0] * n_cluster
    label_peta = [[0] * lebar for _ in range(tinggi)]

    for y in range(tinggi):
        row = kanal[y]
        label_row = label_peta[y]
        for x in range(lebar):
            val = row[x]
            terbaik = 0
            jarak_min = abs(val - pusat[0])
            for i in range(1, n_cluster):
                jarak = abs(val - pusat[i])
                if jarak < jarak_min:
                    jarak_min = jarak
                    terbaik = i
            label_row[x] = terbaik
            jumlah_piksel[terbaik] += 1
            total_nilai[terbaik] += val

    rata_rata = [
        klem(round(total_nilai[i] / jumlah_piksel[i])) if jumlah_piksel[i] > 0 else klem(round(pusat[i]))
        for i in range(n_cluster)
    ]

    hasil = [[0] * lebar for _ in range(tinggi)]
    for y in range(tinggi):
        label_row = label_peta[y]
        hasil_row = hasil[y]
        for x in range(lebar):
            hasil_row[x] = rata_rata[label_row[x]]
    return hasil


def segmentasi_mean_clustering(citra: Citra, n_cluster: int = 3) -> Citra:
    """
    Segmentasi citra berdasarkan intensitas warna menggunakan metode Mean Clustering.
    Membagi rentang [min, max] menjadi n_cluster lalu mengganti setiap piksel
    dengan nilai rata-rata (mean) cluster-nya.
    """
    if n_cluster < 2:
        raise ValueError("Jumlah cluster (n_cluster) harus >= 2.")

    return terapkan_per_kanal(
        citra,
        lambda k, _: _mean_clustering_kanal(k, citra.lebar, citra.tinggi, n_cluster),
    )


def _statistik_blok(kanal, x: int, y: int, w: int, h: int):
    """Hitung (mean, std, count) dari blok (x, y, w, h) pada kanal 2D."""
    count = w * h
    if count == 0:
        return 0.0, 0.0, 0

    total = 0
    total_kuadrat = 0
    for row_idx in range(y, y + h):
        row = kanal[row_idx]
        for col_idx in range(x, x + w):
            val = row[col_idx]
            total += val
            total_kuadrat += val * val

    mean = total / count
    varian = max(0.0, (total_kuadrat / count) - (mean * mean))
    return mean, math.sqrt(varian), count


def _split_quadtree(kanal, x: int, y: int, w: int, h: int, threshold: float, min_size: int, regions: list):
    """Membagi blok secara rekursif menjadi 4 kuadran jika belum homogen."""
    mean, std, count = _statistik_blok(kanal, x, y, w, h)
    if std <= threshold or w < min_size * 2 or h < min_size * 2:
        regions.append((x, y, w, h, mean, count))
        return

    w_mid = w // 2
    h_mid = h // 2
    _split_quadtree(kanal, x, y, w_mid, h_mid, threshold, min_size, regions)
    _split_quadtree(kanal, x + w_mid, y, w - w_mid, h_mid, threshold, min_size, regions)
    _split_quadtree(kanal, x, y + h_mid, w_mid, h - h_mid, threshold, min_size, regions)
    _split_quadtree(kanal, x + w_mid, y + h_mid, w - w_mid, h - h_mid, threshold, min_size, regions)


def _bertetangga(reg_a, reg_b) -> bool:
    """Periksa apakah dua region persegi panjang saling bersentuhan sisi."""
    ax, ay, aw, ah, _, _ = reg_a
    bx, by, bw, bh, _, _ = reg_b

    sentuh_horizontal = (ax + aw == bx or bx + bw == ax) and (ay < by + bh and by < ay + ah)
    sentuh_vertikal = (ay + ah == by or by + bh == ay) and (ax < bx + bw and bx < ax + aw)
    return sentuh_horizontal or sentuh_vertikal


def _split_merge_kanal(kanal, lebar: int, tinggi: int, threshold: float, min_size: int):
    """Segmentasi satu kanal 2D menggunakan metode Split and Merge."""
    regions = []
    _split_quadtree(kanal, 0, 0, lebar, tinggi, threshold, min_size, regions)

    n = len(regions)
    parent = list(range(n))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(a: int, b: int):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for i in range(n):
        for j in range(i + 1, n):
            if abs(regions[i][4] - regions[j][4]) <= threshold and _bertetangga(regions[i], regions[j]):
                union(i, j)

    grup_total = {}
    grup_count = {}
    for idx, reg in enumerate(regions):
        root = find(idx)
        grup_total[root] = grup_total.get(root, 0.0) + reg[4] * reg[5]
        grup_count[root] = grup_count.get(root, 0) + reg[5]

    grup_mean = {
        root: klem(round(grup_total[root] / grup_count[root]))
        for root in grup_total
    }

    hasil = [[0] * lebar for _ in range(tinggi)]
    for idx, (rx, ry, rw, rh, _, _) in enumerate(regions):
        nilai = grup_mean[find(idx)]
        for row_idx in range(ry, ry + rh):
            hasil_row = hasil[row_idx]
            for col_idx in range(rx, rx + rw):
                hasil_row[col_idx] = nilai
    return hasil


def segmentasi_split_merge(citra: Citra, threshold: float = 15.0, min_size: int = 4) -> Citra:
    """
    Segmentasi citra berdasarkan karakteristik statistik menggunakan metode Split and Merge.
    Membagi citra menjadi 4 kuadran secara rekursif (Split) hingga homogen (std <= threshold)
    atau mencapai ukuran minimum, lalu menggabungkan region bertetangga yang serupa (Merge).
    """
    if threshold < 0:
        raise ValueError("Threshold harus >= 0.")
    if min_size < 1:
        raise ValueError("Ukuran blok minimum (min_size) harus >= 1.")

    return terapkan_per_kanal(
        citra,
        lambda k, _: _split_merge_kanal(k, citra.lebar, citra.tinggi, threshold, min_size),
    )


def main(citra_input=None):
    print("\n--- SEGMENTASI CITRA ---")
    print("[1] Segmentasi Intensitas Warna (Mean Clustering)")
    print("[2] Segmentasi Karakteristik (Split and Merge)")
    pilihan = input("Pilih metode segmentasi [1/2]: ").strip()

    if pilihan == "1":
        n_cluster = prompt_int("Masukkan jumlah cluster (minimal 2, misal 3): ", min_val=2)
        hasil = segmentasi_mean_clustering(citra_input, n_cluster=n_cluster)
        judul = f"Mean Clustering (N={n_cluster})"
    elif pilihan == "2":
        threshold = prompt_float("Masukkan threshold standar deviasi (misal 15.0): ")
        min_size = prompt_int("Masukkan ukuran blok minimum (minimal 1, misal 4): ", min_val=1)
        hasil = segmentasi_split_merge(citra_input, threshold=threshold, min_size=min_size)
        judul = f"Split & Merge (T={threshold}, min={min_size})"
    else:
        print("Pilihan tidak valid.")
        return

    display_comparison(citra_input, hasil, judul)


if __name__ == "__main__":
    run_standalone(main)
