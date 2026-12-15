# Pemampatan Citra — Statistical Compression (Huffman Lossless)

- **Citra Masukan**: `img/Tantangan.jpg` (853 × 1280 piksel, mode asli `RGB`)
- **Modul**: `src/op_kompresi.py` (`run()` → `kompresi_huffman()` → `simpan_ke_bin()` → `muat_dari_bin()`)
- **Alur Pipeline Berbasis File**:
  ```text
  img/Tantangan.jpg ──▶ awal.bmp ──▶ terkompresi.bin (PCD1) ──▶ hasil.bmp
  ```
- **Direktori Artefak**: `output/op_kompresi/huffman_rgb/` dan `output/op_kompresi/huffman_gray/`

## Ringkasan Perbandingan Mode RGB vs Grayscale (L)

| Aspek | Opsi [1]: RGB (3 Kanal) | Opsi [2]: Grayscale (L) |
| :--- | ---: | ---: |
| Ukuran Data Piksel Asli | 26,204,160 bit (3,275,520.00 byte) | 8,734,720 bit (1,091,840.00 byte) |
| Ukuran Bitstream Kompresi | 23,927,027 bit (2,990,878.38 byte) | 7,965,349 bit (995,668.62 byte) |
| Rasio Kompresi (Bitstream) | 8.69% | 8.81% |
| Ukuran File `awal.bmp` | 3,276,854 byte | 1,096,758 byte |
| Ukuran File `terkompresi.bin` | 2,994,776 byte | 996,977 byte |
| Efisiensi File di Disk (`.bmp` → `.bin`) | 8.61% | 9.10% |
| Ukuran File `hasil.bmp` | 3,276,854 byte | 1,096,758 byte |
| RMS Error (`awal.bmp` vs `hasil.bmp`) | 0.0000 | 0.0000 |
| PSNR | tak hingga (Lossless Sempurna) | tak hingga (Lossless Sempurna) |
| Status Histogram | `IDENTIK (Citra Sama)` | `IDENTIK (Citra Sama)` |

---

## 1. Opsi [1] — Mode Asli `RGB` (`output/op_kompresi/huffman_rgb/`)

### HASIL PEMAMPATAN: Huffman (Lossless) — Mode `RGB`

| Parameter | Nilai |
| :--- | :--- |
| Metode | Huffman (Lossless) |
| Mode Warna Masukan | `RGB` (3 kanal) |
| Ukuran Data Piksel Asli | 26,204,160 bit (3,275,520.00 byte) |
| Ukuran Bitstream Terkompresi | 23,927,027 bit (2,990,878.38 byte) |
| Rasio Kompresi (Bitstream) | 8.69% |
| RMS Error (`awal.bmp` vs `hasil.bmp`) | 0.0000 (0 piksel berbeda) |
| PSNR | tak hingga (Lossless Sempurna) |

### Pipeline File `.bmp → .bin → .bmp`

| Tahap | File | Ukuran di Disk | Keterangan |
| :--- | :--- | ---: | :--- |
| 1. Encode ke BMP Awal | `output/op_kompresi/huffman_rgb/awal.bmp` | 3,276,854 byte | Citra mentah tak terkompresi |
| 2. Kompresi ke Biner | `output/op_kompresi/huffman_rgb/terkompresi.bin` | 2,994,776 byte | Header `PCD1` (metode `1`), efisiensi **8.61%** |
| 3. Decode ke BMP Hasil | `output/op_kompresi/huffman_rgb/hasil.bmp` | 3,276,854 byte | Hasil rekonstruksi identik dengan `awal.bmp` |

#### Ringkasan Per Kanal

| Kanal | Simbol Unik | Bit Asli | Bit Kompresi | Rasio Kanal | Panjang Kode (Min–Maks) |
| :--- | ---: | ---: | ---: | ---: | :---: |
| Kanal 0 (Red) | 256 | 8,734,720 | 7,903,113 | 9.52% | 5–12 bit |
| Kanal 1 (Green) | 256 | 8,734,720 | 7,956,251 | 8.91% | 5–14 bit |
| Kanal 2 (Blue) | 256 | 8,734,720 | 8,067,663 | 7.64% | 5–14 bit |

### Tree Biner Huffman

#### Kanal 0 (Red)

Ringkasan 4 level teratas dari akar:

```text
Node(frek=1,091,840)
├── [0] Node(frek=453,389)
│   ├── [0] Node(frek=215,159)
│   │   ├── [0] Node(frek=104,306) ...
│   │   └── [1] Node(frek=110,853) ...
│   └── [1] Node(frek=238,230)
│       ├── [0] Node(frek=115,429) ...
│       └── [1] Node(frek=122,801) ...
└── [1] Node(frek=638,451)
    ├── [0] Node(frek=286,089)
    │   ├── [0] Node(frek=136,281) ...
    │   └── [1] Node(frek=149,808) ...
    └── [1] Node(frek=352,362)
        ├── [0] Node(frek=165,183) ...
        └── [1] Node(frek=187,179) ...
```

<details>
<summary>Tree Biner Lengkap Kanal 0 (Red) (256 daun)</summary>

```text
Node(frek=1,091,840)
├── [0] Node(frek=453,389)
│   ├── [0] Node(frek=215,159)
│   │   ├── [0] Node(frek=104,306)
│   │   │   ├── [0] Node(frek=50,868)
│   │   │   │   ├── [0] Node(frek=25,094)
│   │   │   │   │   ├── [0] Daun(simbol=154, frek=12,380)
│   │   │   │   │   └── [1] Node(frek=12,714)
│   │   │   │   │       ├── [0] Node(frek=6,314)
│   │   │   │   │       │   ├── [0] Node(frek=3,141)
│   │   │   │   │       │   │   ├── [0] Daun(simbol=29, frek=1,562)
│   │   │   │   │       │   │   └── [1] Daun(simbol=227, frek=1,579)
│   │   │   │   │       │   └── [1] Node(frek=3,173)
│   │   │   │   │       │       ├── [0] Daun(simbol=32, frek=1,584)
│   │   │   │   │       │       └── [1] Daun(simbol=28, frek=1,589)
│   │   │   │   │       └── [1] Daun(simbol=7, frek=6,400)
│   │   │   │   └── [1] Node(frek=25,774)
│   │   │   │       ├── [0] Node(frek=12,845)
│   │   │   │       │   ├── [0] Node(frek=6,402)
│   │   │   │       │   │   ├── [0] Daun(simbol=17, frek=3,198)
│   │   │   │       │   │   └── [1] Node(frek=3,204)
│   │   │   │       │   │       ├── [0] Daun(simbol=199, frek=1,592)
│   │   │   │       │   │       └── [1] Daun(simbol=27, frek=1,612)
│   │   │   │       │   └── [1] Daun(simbol=131, frek=6,443)
│   │   │   │       └── [1] Daun(simbol=138, frek=12,929)
│   │   │   └── [1] Node(frek=53,438)
│   │   │       ├── [0] Node(frek=26,224)
│   │   │       │   ├── [0] Node(frek=12,979)
│   │   │       │   │   ├── [0] Daun(simbol=174, frek=6,472)
│   │   │       │   │   └── [1] Daun(simbol=173, frek=6,507)
│   │   │       │   └── [1] Node(frek=13,245)
│   │   │       │       ├── [0] Node(frek=6,559)
│   │   │       │       │   ├── [0] Node(frek=3,241)
│   │   │       │       │   │   ├── [0] Daun(simbol=226, frek=1,615)
│   │   │       │       │   │   └── [1] Daun(simbol=108, frek=1,626)
│   │   │       │       │   └── [1] Node(frek=3,318)
│   │   │       │       │       ├── [0] Daun(simbol=228, frek=1,654)
│   │   │       │       │       └── [1] Daun(simbol=26, frek=1,664)
│   │   │       │       └── [1] Node(frek=6,686)
│   │   │       │           ├── [0] Daun(simbol=123, frek=3,338)
│   │   │       │           └── [1] Node(frek=3,348)
│   │   │       │               ├── [0] Daun(simbol=66, frek=1,664)
│   │   │       │               └── [1] Daun(simbol=111, frek=1,684)
│   │   │       └── [1] Node(frek=27,214)
│   │   │           ├── [0] Node(frek=13,530)
│   │   │           │   ├── [0] Node(frek=6,738)
│   │   │           │   │   ├── [0] Daun(simbol=16, frek=3,358)
│   │   │           │   │   └── [1] Node(frek=3,380)
│   │   │           │   │       ├── [0] Daun(simbol=198, frek=1,684)
│   │   │           │   │       └── [1] Daun(simbol=110, frek=1,696)
│   │   │           │   └── [1] Daun(simbol=239, frek=6,792)
│   │   │           └── [1] Node(frek=13,684)
│   │   │               ├── [0] Daun(simbol=240, frek=6,842)
│   │   │               └── [1] Node(frek=6,842)
│   │   │                   ├── [0] Node(frek=3,411)
│   │   │                   │   ├── [0] Daun(simbol=25, frek=1,699)
│   │   │                   │   └── [1] Daun(simbol=197, frek=1,712)
│   │   │                   └── [1] Daun(simbol=244, frek=3,431)
│   │   └── [1] Node(frek=110,853)
│   │       ├── [0] Node(frek=55,031)
│   │       │   ├── [0] Daun(simbol=144, frek=27,498)
│   │       │   └── [1] Daun(simbol=148, frek=27,533)
│   │       └── [1] Node(frek=55,822)
│   │           ├── [0] Node(frek=27,658)
│   │           │   ├── [0] Daun(simbol=153, frek=13,812)
│   │           │   └── [1] Node(frek=13,846)
│   │           │       ├── [0] Daun(simbol=172, frek=6,883)
│   │           │       └── [1] Node(frek=6,963)
│   │           │           ├── [0] Node(frek=3,479)
│   │           │           │   ├── [0] Daun(simbol=109, frek=1,721)
│   │           │           │   └── [1] Daun(simbol=231, frek=1,758)
│   │           │           └── [1] Daun(simbol=182, frek=3,484)
│   │           └── [1] Node(frek=28,164)
│   │               ├── [0] Node(frek=14,043)
│   │               │   ├── [0] Daun(simbol=132, frek=6,994)
│   │               │   └── [1] Daun(simbol=6, frek=7,049)
│   │               └── [1] Node(frek=14,121)
│   │                   ├── [0] Daun(simbol=171, frek=7,054)
│   │                   └── [1] Node(frek=7,067)
│   │                       ├── [0] Node(frek=3,530)
│   │                       │   ├── [0] Daun(simbol=246, frek=1,765)
│   │                       │   └── [1] Node(frek=1,765)
│   │                       │       ├── [0] Daun(simbol=249, frek=834)
│   │                       │       └── [1] Node(frek=931)
│   │                       │           ├── [0] Daun(simbol=252, frek=421)
│   │                       │           └── [1] Daun(simbol=251, frek=510)
│   │                       └── [1] Node(frek=3,537)
│   │                           ├── [0] Daun(simbol=24, frek=1,767)
│   │                           └── [1] Daun(simbol=196, frek=1,770)
│   └── [1] Node(frek=238,230)
│       ├── [0] Node(frek=115,429)
│       │   ├── [0] Node(frek=57,024)
│       │   │   ├── [0] Node(frek=28,348)
│       │   │   │   ├── [0] Daun(simbol=0, frek=14,145)
│       │   │   │   └── [1] Daun(simbol=1, frek=14,203)
│       │   │   └── [1] Daun(simbol=147, frek=28,676)
│       │   └── [1] Node(frek=58,405)
│       │       ├── [0] Node(frek=29,019)
│       │       │   ├── [0] Node(frek=14,393)
│       │       │   │   ├── [0] Node(frek=7,147)
│       │       │   │   │   ├── [0] Node(frek=3,566)
│       │       │   │   │   │   ├── [0] Daun(simbol=230, frek=1,777)
│       │       │   │   │   │   └── [1] Daun(simbol=229, frek=1,789)
│       │       │   │   │   └── [1] Daun(simbol=124, frek=3,581)
│       │       │   │   └── [1] Node(frek=7,246)
│       │       │   │       ├── [0] Node(frek=3,605)
│       │       │   │       │   ├── [0] Daun(simbol=195, frek=1,801)
│       │       │   │       │   └── [1] Daun(simbol=232, frek=1,804)
│       │       │   │       └── [1] Daun(simbol=15, frek=3,641)
│       │       │   └── [1] Daun(simbol=139, frek=14,626)
│       │       └── [1] Daun(simbol=146, frek=29,386)
│       └── [1] Node(frek=122,801)
│           ├── [0] Node(frek=59,983)
│           │   ├── [0] Node(frek=29,763)
│           │   │   ├── [0] Node(frek=14,745)
│           │   │   │   ├── [0] Node(frek=7,332)
│           │   │   │   │   ├── [0] Daun(simbol=181, frek=3,658)
│           │   │   │   │   └── [1] Node(frek=3,674)
│           │   │   │   │       ├── [0] Daun(simbol=193, frek=1,837)
│           │   │   │   │       └── [1] Daun(simbol=233, frek=1,837)
│           │   │   │   └── [1] Daun(simbol=170, frek=7,413)
│           │   │   └── [1] Node(frek=15,018)
│           │   │       ├── [0] Node(frek=7,456)
│           │   │       │   ├── [0] Node(frek=3,726)
│           │   │       │   │   ├── [0] Daun(simbol=234, frek=1,861)
│           │   │       │   │   └── [1] Daun(simbol=194, frek=1,865)
│           │   │       │   └── [1] Daun(simbol=14, frek=3,730)
│           │   │       └── [1] Daun(simbol=5, frek=7,562)
│           │   └── [1] Daun(simbol=145, frek=30,220)
│           └── [1] Node(frek=62,818)
│               ├── [0] Node(frek=30,955)
│               │   ├── [0] Node(frek=15,337)
│               │   │   ├── [0] Node(frek=7,582)
│               │   │   │   ├── [0] Node(frek=3,773)
│               │   │   │   │   ├── [0] Daun(simbol=112, frek=1,880)
│               │   │   │   │   └── [1] Node(frek=1,893)
│               │   │   │   │       ├── [0] Daun(simbol=96, frek=938)
│               │   │   │   │       └── [1] Daun(simbol=88, frek=955)
│               │   │   │   └── [1] Node(frek=3,809)
│               │   │   │       ├── [0] Daun(simbol=23, frek=1,901)
│               │   │   │       └── [1] Daun(simbol=192, frek=1,908)
│               │   │   └── [1] Node(frek=7,755)
│               │   │       ├── [0] Node(frek=3,871)
│               │   │       │   ├── [0] Node(frek=1,929)
│               │   │       │   │   ├── [0] Daun(simbol=85, frek=964)
│               │   │       │   │   └── [1] Daun(simbol=95, frek=965)
│               │   │       │   └── [1] Node(frek=1,942)
│               │   │       │       ├── [0] Daun(simbol=94, frek=969)
│               │   │       │       └── [1] Daun(simbol=89, frek=973)
│               │   │       └── [1] Daun(simbol=125, frek=3,884)
│               │   └── [1] Node(frek=15,618)
│               │       ├── [0] Daun(simbol=169, frek=7,797)
│               │       └── [1] Daun(simbol=242, frek=7,821)
│               └── [1] Node(frek=31,863)
│                   ├── [0] Node(frek=15,762)
│                   │   ├── [0] Node(frek=7,860)
│                   │   │   ├── [0] Node(frek=3,906)
│                   │   │   │   ├── [0] Daun(simbol=113, frek=1,950)
│                   │   │   │   └── [1] Daun(simbol=191, frek=1,956)
│                   │   │   └── [1] Node(frek=3,954)
│                   │   │       ├── [0] Node(frek=1,967)
│                   │   │       │   ├── [0] Daun(simbol=90, frek=978)
│                   │   │       │   └── [1] Daun(simbol=93, frek=989)
│                   │   │       └── [1] Node(frek=1,987)
│                   │   │           ├── [0] Daun(simbol=92, frek=992)
│                   │   │           └── [1] Daun(simbol=98, frek=995)
│                   │   └── [1] Daun(simbol=133, frek=7,902)
│                   └── [1] Node(frek=16,101)
│                       ├── [0] Node(frek=7,947)
│                       │   ├── [0] Daun(simbol=13, frek=3,958)
│                       │   └── [1] Daun(simbol=180, frek=3,989)
│                       └── [1] Node(frek=8,154)
│                           ├── [0] Node(frek=4,055)
│                           │   ├── [0] Node(frek=2,017)
│                           │   │   ├── [0] Daun(simbol=86, frek=1,001)
│                           │   │   └── [1] Daun(simbol=97, frek=1,016)
│                           │   └── [1] Daun(simbol=189, frek=2,038)
│                           └── [1] Node(frek=4,099)
│                               ├── [0] Node(frek=2,046)
│                               │   ├── [0] Daun(simbol=84, frek=1,021)
│                               │   └── [1] Daun(simbol=87, frek=1,025)
│                               └── [1] Daun(simbol=22, frek=2,053)
└── [1] Node(frek=638,451)
    ├── [0] Node(frek=286,089)
    │   ├── [0] Node(frek=136,281)
    │   │   ├── [0] Node(frek=66,184)
    │   │   │   ├── [0] Node(frek=32,856)
    │   │   │   │   ├── [0] Daun(simbol=152, frek=16,354)
    │   │   │   │   └── [1] Daun(simbol=140, frek=16,502)
    │   │   │   └── [1] Node(frek=33,328)
    │   │   │       ├── [0] Node(frek=16,554)
    │   │   │       │   ├── [0] Daun(simbol=168, frek=8,236)
    │   │   │       │   └── [1] Node(frek=8,318)
    │   │   │       │       ├── [0] Node(frek=4,140)
    │   │   │       │       │   ├── [0] Daun(simbol=190, frek=2,060)
    │   │   │       │       │   └── [1] Node(frek=2,080)
    │   │   │       │       │       ├── [0] Daun(simbol=91, frek=1,032)
    │   │   │       │       │       └── [1] Daun(simbol=101, frek=1,048)
    │   │   │       │       └── [1] Daun(simbol=126, frek=4,178)
    │   │   │       └── [1] Node(frek=16,774)
    │   │   │           ├── [0] Daun(simbol=241, frek=8,327)
    │   │   │           └── [1] Node(frek=8,447)
    │   │   │               ├── [0] Node(frek=4,201)
    │   │   │               │   ├── [0] Daun(simbol=235, frek=2,092)
    │   │   │               │   └── [1] Daun(simbol=114, frek=2,109)
    │   │   │               └── [1] Node(frek=4,246)
    │   │   │                   ├── [0] Node(frek=2,114)
    │   │   │                   │   ├── [0] Daun(simbol=100, frek=1,051)
    │   │   │                   │   └── [1] Daun(simbol=83, frek=1,063)
    │   │   │                   └── [1] Node(frek=2,132)
    │   │   │                       ├── [0] Daun(simbol=102, frek=1,065)
    │   │   │                       └── [1] Daun(simbol=248, frek=1,067)
    │   │   └── [1] Node(frek=70,097)
    │   │       ├── [0] Node(frek=34,409)
    │   │       │   ├── [0] Node(frek=17,071)
    │   │       │   │   ├── [0] Daun(simbol=134, frek=8,488)
    │   │       │   │   └── [1] Daun(simbol=167, frek=8,583)
    │   │       │   └── [1] Node(frek=17,338)
    │   │       │       ├── [0] Daun(simbol=166, frek=8,632)
    │   │       │       └── [1] Node(frek=8,706)
    │   │       │           ├── [0] Node(frek=4,327)
    │   │       │           │   ├── [0] Daun(simbol=115, frek=2,147)
    │   │       │           │   └── [1] Node(frek=2,180)
    │   │       │           │       ├── [0] Daun(simbol=99, frek=1,084)
    │   │       │           │       └── [1] Daun(simbol=80, frek=1,096)
    │   │       │           └── [1] Daun(simbol=127, frek=4,379)
    │   │       └── [1] Node(frek=35,688)
    │   │           ├── [0] Node(frek=17,682)
    │   │           │   ├── [0] Node(frek=8,806)
    │   │           │   │   ├── [0] Daun(simbol=12, frek=4,395)
    │   │           │   │   └── [1] Node(frek=4,411)
    │   │           │   │       ├── [0] Daun(simbol=21, frek=2,205)
    │   │           │   │       └── [1] Node(frek=2,206)
    │   │           │   │           ├── [0] Daun(simbol=81, frek=1,099)
    │   │           │   │           └── [1] Daun(simbol=82, frek=1,107)
    │   │           │   └── [1] Node(frek=8,876)
    │   │           │       ├── [0] Daun(simbol=11, frek=4,422)
    │   │           │       └── [1] Daun(simbol=179, frek=4,454)
    │   │           └── [1] Node(frek=18,006)
    │   │               ├── [0] Daun(simbol=165, frek=8,979)
    │   │               └── [1] Daun(simbol=4, frek=9,027)
    │   └── [1] Node(frek=149,808)
    │       ├── [0] Node(frek=73,773)
    │       │   ├── [0] Node(frek=36,653)
    │       │   │   ├── [0] Node(frek=18,232)
    │       │   │   │   ├── [0] Daun(simbol=164, frek=9,107)
    │       │   │   │   └── [1] Node(frek=9,125)
    │       │   │   │       ├── [0] Node(frek=4,532)
    │       │   │   │       │   ├── [0] Daun(simbol=116, frek=2,260)
    │       │   │   │       │   └── [1] Daun(simbol=188, frek=2,272)
    │       │   │   │       └── [1] Node(frek=4,593)
    │       │   │   │           ├── [0] Daun(simbol=117, frek=2,279)
    │       │   │   │           └── [1] Node(frek=2,314)
    │       │   │   │               ├── [0] Daun(simbol=103, frek=1,154)
    │       │   │   │               └── [1] Daun(simbol=215, frek=1,160)
    │       │   │   └── [1] Daun(simbol=151, frek=18,421)
    │       │   └── [1] Node(frek=37,120)
    │       │       ├── [0] Node(frek=18,472)
    │       │       │   ├── [0] Daun(simbol=163, frek=9,204)
    │       │       │   └── [1] Daun(simbol=161, frek=9,268)
    │       │       └── [1] Node(frek=18,648)
    │       │           ├── [0] Daun(simbol=162, frek=9,286)
    │       │           └── [1] Node(frek=9,362)
    │       │               ├── [0] Node(frek=4,676)
    │       │               │   ├── [0] Daun(simbol=118, frek=2,327)
    │       │               │   └── [1] Node(frek=2,349)
    │       │               │       ├── [0] Daun(simbol=216, frek=1,174)
    │       │               │       └── [1] Daun(simbol=75, frek=1,175)
    │       │               └── [1] Daun(simbol=238, frek=4,686)
    │       └── [1] Node(frek=76,035)
    │           ├── [0] Node(frek=37,793)
    │           │   ├── [0] Daun(simbol=141, frek=18,886)
    │           │   └── [1] Node(frek=18,907)
    │           │       ├── [0] Node(frek=9,425)
    │           │       │   ├── [0] Daun(simbol=10, frek=4,705)
    │           │       │   └── [1] Node(frek=4,720)
    │           │       │       ├── [0] Daun(simbol=245, frek=2,353)
    │           │       │       └── [1] Node(frek=2,367)
    │           │       │           ├── [0] Daun(simbol=214, frek=1,182)
    │           │       │           └── [1] Node(frek=1,185)
    │           │       │               ├── [0] Node(frek=576)
    │           │       │               │   ├── [0] Daun(simbol=254, frek=262)
    │           │       │               │   └── [1] Daun(simbol=253, frek=314)
    │           │       │               └── [1] Daun(simbol=250, frek=609)
    │           │       └── [1] Daun(simbol=159, frek=9,482)
    │           └── [1] Node(frek=38,242)
    │               ├── [0] Node(frek=19,085)
    │               │   ├── [0] Node(frek=9,542)
    │               │   │   ├── [0] Daun(simbol=9, frek=4,762)
    │               │   │   └── [1] Node(frek=4,780)
    │               │   │       ├── [0] Node(frek=2,384)
    │               │   │       │   ├── [0] Daun(simbol=79, frek=1,189)
    │               │   │       │   └── [1] Daun(simbol=78, frek=1,195)
    │               │   │       └── [1] Daun(simbol=187, frek=2,396)
    │               │   └── [1] Daun(simbol=160, frek=9,543)
    │               └── [1] Node(frek=19,157)
    │                   ├── [0] Daun(simbol=135, frek=9,545)
    │                   └── [1] Daun(simbol=158, frek=9,612)
    └── [1] Node(frek=352,362)
        ├── [0] Node(frek=165,183)
        │   ├── [0] Node(frek=80,829)
        │   │   ├── [0] Node(frek=39,575)
        │   │   │   ├── [0] Node(frek=19,582)
        │   │   │   │   ├── [0] Node(frek=9,728)
        │   │   │   │   │   ├── [0] Node(frek=4,846)
        │   │   │   │   │   │   ├── [0] Daun(simbol=236, frek=2,410)
        │   │   │   │   │   │   └── [1] Node(frek=2,436)
        │   │   │   │   │   │       ├── [0] Daun(simbol=209, frek=1,217)
        │   │   │   │   │   │       └── [1] Daun(simbol=219, frek=1,219)
        │   │   │   │   │   └── [1] Daun(simbol=128, frek=4,882)
        │   │   │   │   └── [1] Node(frek=9,854)
        │   │   │   │       ├── [0] Daun(simbol=243, frek=4,926)
        │   │   │   │       └── [1] Node(frek=4,928)
        │   │   │   │           ├── [0] Daun(simbol=20, frek=2,458)
        │   │   │   │           └── [1] Node(frek=2,470)
        │   │   │   │               ├── [0] Daun(simbol=218, frek=1,232)
        │   │   │   │               └── [1] Daun(simbol=77, frek=1,238)
        │   │   │   └── [1] Node(frek=19,993)
        │   │   │       ├── [0] Node(frek=9,945)
        │   │   │       │   ├── [0] Daun(simbol=178, frek=4,946)
        │   │   │       │   └── [1] Node(frek=4,999)
        │   │   │       │       ├── [0] Node(frek=2,491)
        │   │   │       │       │   ├── [0] Daun(simbol=247, frek=1,238)
        │   │   │       │       │   └── [1] Daun(simbol=46, frek=1,253)
        │   │   │       │       └── [1] Node(frek=2,508)
        │   │   │       │           ├── [0] Daun(simbol=213, frek=1,253)
        │   │   │       │           └── [1] Daun(simbol=220, frek=1,255)
        │   │   │       └── [1] Daun(simbol=157, frek=10,048)
        │   │   └── [1] Node(frek=41,254)
        │   │       ├── [0] Node(frek=20,480)
        │   │       │   ├── [0] Node(frek=10,200)
        │   │       │   │   ├── [0] Node(frek=5,084)
        │   │       │   │   │   ├── [0] Node(frek=2,533)
        │   │       │   │   │   │   ├── [0] Daun(simbol=49, frek=1,262)
        │   │       │   │   │   │   └── [1] Daun(simbol=74, frek=1,271)
        │   │       │   │   │   └── [1] Daun(simbol=119, frek=2,551)
        │   │       │   │   └── [1] Node(frek=5,116)
        │   │       │   │       ├── [0] Node(frek=2,551)
        │   │       │   │       │   ├── [0] Daun(simbol=211, frek=1,271)
        │   │       │   │       │   └── [1] Daun(simbol=210, frek=1,280)
        │   │       │   │       └── [1] Node(frek=2,565)
        │   │       │   │           ├── [0] Daun(simbol=38, frek=1,281)
        │   │       │   │           └── [1] Daun(simbol=44, frek=1,284)
        │   │       │   └── [1] Daun(simbol=3, frek=10,280)
        │   │       └── [1] Daun(simbol=150, frek=20,774)
        │   └── [1] Node(frek=84,354)
        │       ├── [0] Node(frek=41,825)
        │       │   ├── [0] Node(frek=20,793)
        │       │   │   ├── [0] Node(frek=10,350)
        │       │   │   │   ├── [0] Node(frek=5,155)
        │       │   │   │   │   ├── [0] Node(frek=2,572)
        │       │   │   │   │   │   ├── [0] Daun(simbol=217, frek=1,285)
        │       │   │   │   │   │   └── [1] Daun(simbol=42, frek=1,287)
        │       │   │   │   │   └── [1] Node(frek=2,583)
        │       │   │   │   │       ├── [0] Daun(simbol=104, frek=1,287)
        │       │   │   │   │       └── [1] Daun(simbol=221, frek=1,296)
        │       │   │   │   └── [1] Node(frek=5,195)
        │       │   │   │       ├── [0] Daun(simbol=186, frek=2,597)
        │       │   │   │       └── [1] Node(frek=2,598)
        │       │   │   │           ├── [0] Daun(simbol=208, frek=1,297)
        │       │   │   │           └── [1] Daun(simbol=37, frek=1,301)
        │       │   │   └── [1] Daun(simbol=136, frek=10,443)
        │       │   └── [1] Node(frek=21,032)
        │       │       ├── [0] Node(frek=10,480)
        │       │       │   ├── [0] Node(frek=5,230)
        │       │       │   │   ├── [0] Node(frek=2,606)
        │       │       │   │   │   ├── [0] Daun(simbol=76, frek=1,302)
        │       │       │   │   │   └── [1] Daun(simbol=47, frek=1,304)
        │       │       │   │   └── [1] Node(frek=2,624)
        │       │       │   │       ├── [0] Daun(simbol=50, frek=1,310)
        │       │       │   │       └── [1] Daun(simbol=41, frek=1,314)
        │       │       │   └── [1] Daun(simbol=177, frek=5,250)
        │       │       └── [1] Daun(simbol=156, frek=10,552)
        │       └── [1] Node(frek=42,529)
        │           ├── [0] Node(frek=21,196)
        │           │   ├── [0] Node(frek=10,571)
        │           │   │   ├── [0] Daun(simbol=129, frek=5,281)
        │           │   │   └── [1] Node(frek=5,290)
        │           │   │       ├── [0] Node(frek=2,643)
        │           │   │       │   ├── [0] Daun(simbol=212, frek=1,321)
        │           │   │       │   └── [1] Daun(simbol=48, frek=1,322)
        │           │   │       └── [1] Node(frek=2,647)
        │           │   │           ├── [0] Daun(simbol=73, frek=1,323)
        │           │   │           └── [1] Daun(simbol=222, frek=1,324)
        │           │   └── [1] Node(frek=10,625)
        │           │       ├── [0] Daun(simbol=8, frek=5,311)
        │           │       └── [1] Node(frek=5,314)
        │           │           ├── [0] Daun(simbol=185, frek=2,656)
        │           │           └── [1] Node(frek=2,658)
        │           │               ├── [0] Daun(simbol=43, frek=1,327)
        │           │               └── [1] Daun(simbol=105, frek=1,331)
        │           └── [1] Daun(simbol=142, frek=21,333)
        └── [1] Node(frek=187,179)
            ├── [0] Node(frek=90,385)
            │   ├── [0] Node(frek=44,124)
            │   │   ├── [0] Node(frek=21,746)
            │   │   │   ├── [0] Node(frek=10,795)
            │   │   │   │   ├── [0] Node(frek=5,368)
            │   │   │   │   │   ├── [0] Node(frek=2,678)
            │   │   │   │   │   │   ├── [0] Daun(simbol=207, frek=1,338)
            │   │   │   │   │   │   └── [1] Daun(simbol=39, frek=1,340)
            │   │   │   │   │   └── [1] Daun(simbol=120, frek=2,690)
            │   │   │   │   └── [1] Node(frek=5,427)
            │   │   │   │       ├── [0] Node(frek=2,700)
            │   │   │   │       │   ├── [0] Daun(simbol=223, frek=1,341)
            │   │   │   │       │   └── [1] Daun(simbol=52, frek=1,359)
            │   │   │   │       └── [1] Node(frek=2,727)
            │   │   │   │           ├── [0] Daun(simbol=61, frek=1,363)
            │   │   │   │           └── [1] Daun(simbol=40, frek=1,364)
            │   │   │   └── [1] Node(frek=10,951)
            │   │   │       ├── [0] Node(frek=5,467)
            │   │   │       │   ├── [0] Node(frek=2,733)
            │   │   │       │   │   ├── [0] Daun(simbol=45, frek=1,366)
            │   │   │       │   │   └── [1] Daun(simbol=51, frek=1,367)
            │   │   │       │   └── [1] Daun(simbol=19, frek=2,734)
            │   │   │       └── [1] Daun(simbol=176, frek=5,484)
            │   │   └── [1] Node(frek=22,378)
            │   │       ├── [0] Node(frek=11,172)
            │   │       │   ├── [0] Node(frek=5,529)
            │   │       │   │   ├── [0] Node(frek=2,749)
            │   │       │   │   │   ├── [0] Daun(simbol=72, frek=1,373)
            │   │       │   │   │   └── [1] Daun(simbol=70, frek=1,376)
            │   │       │   │   └── [1] Node(frek=2,780)
            │   │       │   │       ├── [0] Daun(simbol=204, frek=1,377)
            │   │       │   │       └── [1] Daun(simbol=59, frek=1,403)
            │   │       │   └── [1] Node(frek=5,643)
            │   │       │       ├── [0] Node(frek=2,815)
            │   │       │       │   ├── [0] Daun(simbol=57, frek=1,404)
            │   │       │       │   └── [1] Daun(simbol=53, frek=1,411)
            │   │       │       └── [1] Node(frek=2,828)
            │   │       │           ├── [0] Daun(simbol=206, frek=1,412)
            │   │       │           └── [1] Daun(simbol=55, frek=1,416)
            │   │       └── [1] Daun(simbol=155, frek=11,206)
            │   └── [1] Node(frek=46,261)
            │       ├── [0] Node(frek=22,973)
            │       │   ├── [0] Node(frek=11,455)
            │       │   │   ├── [0] Node(frek=5,692)
            │       │   │   │   ├── [0] Node(frek=2,840)
            │       │   │   │   │   ├── [0] Daun(simbol=35, frek=1,418)
            │       │   │   │   │   └── [1] Daun(simbol=36, frek=1,422)
            │       │   │   │   └── [1] Node(frek=2,852)
            │       │   │   │       ├── [0] Daun(simbol=62, frek=1,425)
            │       │   │   │       └── [1] Daun(simbol=106, frek=1,427)
            │       │   │   └── [1] Node(frek=5,763)
            │       │   │       ├── [0] Node(frek=2,874)
            │       │   │       │   ├── [0] Daun(simbol=224, frek=1,430)
            │       │   │       │   └── [1] Daun(simbol=71, frek=1,444)
            │       │   │       └── [1] Daun(simbol=121, frek=2,889)
            │       │   └── [1] Daun(simbol=2, frek=11,518)
            │       └── [1] Node(frek=23,288)
            │           ├── [0] Node(frek=11,629)
            │           │   ├── [0] Node(frek=5,806)
            │           │   │   ├── [0] Node(frek=2,901)
            │           │   │   │   ├── [0] Daun(simbol=205, frek=1,450)
            │           │   │   │   └── [1] Daun(simbol=54, frek=1,451)
            │           │   │   └── [1] Daun(simbol=184, frek=2,905)
            │           │   └── [1] Daun(simbol=130, frek=5,823)
            │           └── [1] Daun(simbol=137, frek=11,659)
            └── [1] Node(frek=96,794)
                ├── [0] Node(frek=47,931)
                │   ├── [0] Node(frek=23,611)
                │   │   ├── [0] Node(frek=11,751)
                │   │   │   ├── [0] Node(frek=5,864)
                │   │   │   │   ├── [0] Daun(simbol=18, frek=2,932)
                │   │   │   │   └── [1] Daun(simbol=237, frek=2,932)
                │   │   │   └── [1] Node(frek=5,887)
                │   │   │       ├── [0] Node(frek=2,941)
                │   │   │       │   ├── [0] Daun(simbol=60, frek=1,468)
                │   │   │       │   └── [1] Daun(simbol=34, frek=1,473)
                │   │   │       └── [1] Node(frek=2,946)
                │   │   │           ├── [0] Daun(simbol=56, frek=1,473)
                │   │   │           └── [1] Daun(simbol=200, frek=1,473)
                │   │   └── [1] Node(frek=11,860)
                │   │       ├── [0] Daun(simbol=175, frek=5,916)
                │   │       └── [1] Node(frek=5,944)
                │   │           ├── [0] Node(frek=2,950)
                │   │           │   ├── [0] Daun(simbol=30, frek=1,474)
                │   │           │   └── [1] Daun(simbol=203, frek=1,476)
                │   │           └── [1] Node(frek=2,994)
                │   │               ├── [0] Daun(simbol=58, frek=1,497)
                │   │               └── [1] Daun(simbol=64, frek=1,497)
                │   └── [1] Node(frek=24,320)
                │       ├── [0] Node(frek=12,034)
                │       │   ├── [0] Node(frek=5,993)
                │       │   │   ├── [0] Daun(simbol=122, frek=2,995)
                │       │   │   └── [1] Node(frek=2,998)
                │       │   │       ├── [0] Daun(simbol=68, frek=1,498)
                │       │   │       └── [1] Daun(simbol=33, frek=1,500)
                │       │   └── [1] Node(frek=6,041)
                │       │       ├── [0] Node(frek=3,010)
                │       │       │   ├── [0] Daun(simbol=63, frek=1,504)
                │       │       │   └── [1] Daun(simbol=201, frek=1,506)
                │       │       └── [1] Daun(simbol=183, frek=3,031)
                │       └── [1] Node(frek=12,286)
                │           ├── [0] Node(frek=6,097)
                │           │   ├── [0] Node(frek=3,042)
                │           │   │   ├── [0] Daun(simbol=225, frek=1,519)
                │           │   │   └── [1] Daun(simbol=67, frek=1,523)
                │           │   └── [1] Node(frek=3,055)
                │           │       ├── [0] Daun(simbol=69, frek=1,523)
                │           │       └── [1] Daun(simbol=65, frek=1,532)
                │           └── [1] Node(frek=6,189)
                │               ├── [0] Node(frek=3,084)
                │               │   ├── [0] Daun(simbol=31, frek=1,539)
                │               │   └── [1] Daun(simbol=107, frek=1,545)
                │               └── [1] Node(frek=3,105)
                │                   ├── [0] Daun(simbol=202, frek=1,547)
                │                   └── [1] Daun(simbol=255, frek=1,558)
                └── [1] Node(frek=48,863)
                    ├── [0] Daun(simbol=143, frek=24,350)
                    └── [1] Daun(simbol=149, frek=24,513)
```

</details>

#### Kanal 1 (Green)

Ringkasan 4 level teratas dari akar:

```text
Node(frek=1,091,840)
├── [0] Node(frek=455,767)
│   ├── [0] Node(frek=215,701)
│   │   ├── [0] Node(frek=105,365) ...
│   │   └── [1] Node(frek=110,336) ...
│   └── [1] Node(frek=240,066)
│       ├── [0] Node(frek=116,032) ...
│       └── [1] Node(frek=124,034) ...
└── [1] Node(frek=636,073)
    ├── [0] Node(frek=276,400)
    │   ├── [0] Node(frek=133,766) ...
    │   └── [1] Node(frek=142,634) ...
    └── [1] Node(frek=359,673)
        ├── [0] Node(frek=165,470) ...
        └── [1] Node(frek=194,203) ...
```

<details>
<summary>Tree Biner Lengkap Kanal 1 (Green) (256 daun)</summary>

```text
Node(frek=1,091,840)
├── [0] Node(frek=455,767)
│   ├── [0] Node(frek=215,701)
│   │   ├── [0] Node(frek=105,365)
│   │   │   ├── [0] Node(frek=52,473)
│   │   │   │   ├── [0] Node(frek=26,122)
│   │   │   │   │   ├── [0] Node(frek=13,060)
│   │   │   │   │   │   ├── [0] Daun(simbol=139, frek=6,513)
│   │   │   │   │   │   └── [1] Daun(simbol=239, frek=6,547)
│   │   │   │   │   └── [1] Daun(simbol=117, frek=13,062)
│   │   │   │   └── [1] Daun(simbol=122, frek=26,351)
│   │   │   └── [1] Node(frek=52,892)
│   │   │       ├── [0] Node(frek=26,426)
│   │   │       │   ├── [0] Node(frek=13,187)
│   │   │       │   │   ├── [0] Node(frek=6,592)
│   │   │       │   │   │   ├── [0] Node(frek=3,286)
│   │   │       │   │   │   │   ├── [0] Daun(simbol=38, frek=1,639)
│   │   │       │   │   │   │   └── [1] Daun(simbol=45, frek=1,647)
│   │   │       │   │   │   └── [1] Node(frek=3,306)
│   │   │       │   │   │       ├── [0] Daun(simbol=52, frek=1,651)
│   │   │       │   │   │       └── [1] Daun(simbol=48, frek=1,655)
│   │   │       │   │   └── [1] Daun(simbol=138, frek=6,595)
│   │   │       │   └── [1] Node(frek=13,239)
│   │   │       │       ├── [0] Daun(simbol=7, frek=6,606)
│   │   │       │       └── [1] Node(frek=6,633)
│   │   │       │           ├── [0] Node(frek=3,313)
│   │   │       │           │   ├── [0] Daun(simbol=51, frek=1,656)
│   │   │       │           │   └── [1] Daun(simbol=91, frek=1,657)
│   │   │       │           └── [1] Node(frek=3,320)
│   │   │       │               ├── [0] Daun(simbol=35, frek=1,660)
│   │   │       │               └── [1] Daun(simbol=47, frek=1,660)
│   │   │       └── [1] Daun(simbol=125, frek=26,466)
│   │   └── [1] Node(frek=110,336)
│   │       ├── [0] Node(frek=54,249)
│   │       │   ├── [0] Node(frek=26,986)
│   │       │   │   ├── [0] Node(frek=13,455)
│   │       │   │   │   ├── [0] Node(frek=6,721)
│   │       │   │   │   │   ├── [0] Node(frek=3,340)
│   │       │   │   │   │   │   ├── [0] Daun(simbol=92, frek=1,670)
│   │       │   │   │   │   │   └── [1] Daun(simbol=179, frek=1,670)
│   │       │   │   │   │   └── [1] Node(frek=3,381)
│   │       │   │   │   │       ├── [0] Daun(simbol=205, frek=1,686)
│   │       │   │   │   │       └── [1] Daun(simbol=37, frek=1,695)
│   │       │   │   │   └── [1] Daun(simbol=111, frek=6,734)
│   │       │   │   └── [1] Node(frek=13,531)
│   │       │   │       ├── [0] Daun(simbol=241, frek=6,756)
│   │       │   │       └── [1] Daun(simbol=140, frek=6,775)
│   │       │   └── [1] Node(frek=27,263)
│   │       │       ├── [0] Node(frek=13,597)
│   │       │       │   ├── [0] Daun(simbol=163, frek=6,776)
│   │       │       │   └── [1] Daun(simbol=134, frek=6,821)
│   │       │       └── [1] Node(frek=13,666)
│   │       │           ├── [0] Node(frek=6,826)
│   │       │           │   ├── [0] Node(frek=3,398)
│   │       │           │   │   ├── [0] Daun(simbol=39, frek=1,698)
│   │       │           │   │   └── [1] Daun(simbol=40, frek=1,700)
│   │       │           │   └── [1] Node(frek=3,428)
│   │       │           │       ├── [0] Daun(simbol=54, frek=1,712)
│   │       │           │       └── [1] Daun(simbol=180, frek=1,716)
│   │       │           └── [1] Daun(simbol=141, frek=6,840)
│   │       └── [1] Node(frek=56,087)
│   │           ├── [0] Node(frek=27,771)
│   │           │   ├── [0] Node(frek=13,775)
│   │           │   │   ├── [0] Node(frek=6,869)
│   │           │   │   │   ├── [0] Daun(simbol=103, frek=3,430)
│   │           │   │   │   └── [1] Node(frek=3,439)
│   │           │   │   │       ├── [0] Daun(simbol=26, frek=1,718)
│   │           │   │   │       └── [1] Node(frek=1,721)
│   │           │   │   │           ├── [0] Daun(simbol=215, frek=839)
│   │           │   │   │           └── [1] Node(frek=882)
│   │           │   │   │               ├── [0] Daun(simbol=231, frek=420)
│   │           │   │   │               └── [1] Daun(simbol=222, frek=462)
│   │           │   │   └── [1] Node(frek=6,906)
│   │           │   │       ├── [0] Node(frek=3,450)
│   │           │   │       │   ├── [0] Daun(simbol=33, frek=1,722)
│   │           │   │       │   └── [1] Daun(simbol=36, frek=1,728)
│   │           │   │       └── [1] Node(frek=3,456)
│   │           │   │           ├── [0] Daun(simbol=41, frek=1,728)
│   │           │   │           └── [1] Daun(simbol=204, frek=1,728)
│   │           │   └── [1] Node(frek=13,996)
│   │           │       ├── [0] Node(frek=6,950)
│   │           │       │   ├── [0] Daun(simbol=171, frek=3,471)
│   │           │       │   └── [1] Node(frek=3,479)
│   │           │       │       ├── [0] Daun(simbol=28, frek=1,732)
│   │           │       │       └── [1] Daun(simbol=43, frek=1,747)
│   │           │       └── [1] Node(frek=7,046)
│   │           │           ├── [0] Node(frek=3,513)
│   │           │           │   ├── [0] Daun(simbol=190, frek=1,751)
│   │           │           │   └── [1] Daun(simbol=30, frek=1,762)
│   │           │           └── [1] Node(frek=3,533)
│   │           │               ├── [0] Daun(simbol=93, frek=1,766)
│   │           │               └── [1] Daun(simbol=32, frek=1,767)
│   │           └── [1] Daun(simbol=124, frek=28,316)
│   └── [1] Node(frek=240,066)
│       ├── [0] Node(frek=116,032)
│       │   ├── [0] Node(frek=57,415)
│       │   │   ├── [0] Node(frek=28,447)
│       │   │   │   ├── [0] Node(frek=14,169)
│       │   │   │   │   ├── [0] Daun(simbol=142, frek=7,069)
│       │   │   │   │   └── [1] Node(frek=7,100)
│       │   │   │   │       ├── [0] Node(frek=3,544)
│       │   │   │   │       │   ├── [0] Daun(simbol=42, frek=1,769)
│       │   │   │   │       │   └── [1] Daun(simbol=191, frek=1,775)
│       │   │   │   │       └── [1] Node(frek=3,556)
│       │   │   │   │           ├── [0] Daun(simbol=178, frek=1,777)
│       │   │   │   │           └── [1] Daun(simbol=27, frek=1,779)
│       │   │   │   └── [1] Node(frek=14,278)
│       │   │   │       ├── [0] Daun(simbol=162, frek=7,118)
│       │   │   │       └── [1] Daun(simbol=133, frek=7,160)
│       │   │   └── [1] Daun(simbol=123, frek=28,968)
│       │   └── [1] Node(frek=58,617)
│       │       ├── [0] Node(frek=29,043)
│       │       │   ├── [0] Node(frek=14,444)
│       │       │   │   ├── [0] Node(frek=7,190)
│       │       │   │   │   ├── [0] Node(frek=3,575)
│       │       │   │   │   │   ├── [0] Daun(simbol=25, frek=1,780)
│       │       │   │   │   │   └── [1] Daun(simbol=34, frek=1,795)
│       │       │   │   │   └── [1] Node(frek=3,615)
│       │       │   │   │       ├── [0] Daun(simbol=44, frek=1,806)
│       │       │   │   │       └── [1] Daun(simbol=29, frek=1,809)
│       │       │   │   └── [1] Node(frek=7,254)
│       │       │   │       ├── [0] Daun(simbol=197, frek=3,618)
│       │       │   │       └── [1] Node(frek=3,636)
│       │       │   │           ├── [0] Node(frek=1,815)
│       │       │   │           │   ├── [0] Daun(simbol=214, frek=903)
│       │       │   │           │   └── [1] Daun(simbol=234, frek=912)
│       │       │   │           └── [1] Daun(simbol=177, frek=1,821)
│       │       │   └── [1] Node(frek=14,599)
│       │       │       ├── [0] Daun(simbol=143, frek=7,294)
│       │       │       └── [1] Node(frek=7,305)
│       │       │           ├── [0] Daun(simbol=200, frek=3,647)
│       │       │           └── [1] Daun(simbol=237, frek=3,658)
│       │       └── [1] Node(frek=29,574)
│       │           ├── [0] Node(frek=14,718)
│       │           │   ├── [0] Node(frek=7,348)
│       │           │   │   ├── [0] Node(frek=3,658)
│       │           │   │   │   ├── [0] Daun(simbol=24, frek=1,825)
│       │           │   │   │   └── [1] Daun(simbol=94, frek=1,833)
│       │           │   │   └── [1] Node(frek=3,690)
│       │           │   │       ├── [0] Daun(simbol=189, frek=1,840)
│       │           │   │       └── [1] Daun(simbol=192, frek=1,850)
│       │           │   └── [1] Daun(simbol=144, frek=7,370)
│       │           └── [1] Node(frek=14,856)
│       │               ├── [0] Node(frek=7,402)
│       │               │   ├── [0] Daun(simbol=104, frek=3,693)
│       │               │   └── [1] Daun(simbol=13, frek=3,709)
│       │               └── [1] Node(frek=7,454)
│       │                   ├── [0] Node(frek=3,725)
│       │                   │   ├── [0] Daun(simbol=181, frek=1,852)
│       │                   │   └── [1] Daun(simbol=31, frek=1,873)
│       │                   └── [1] Daun(simbol=170, frek=3,729)
│       └── [1] Node(frek=124,034)
│           ├── [0] Node(frek=60,816)
│           │   ├── [0] Node(frek=30,152)
│           │   │   ├── [0] Node(frek=15,009)
│           │   │   │   ├── [0] Daun(simbol=6, frek=7,463)
│           │   │   │   └── [1] Daun(simbol=132, frek=7,546)
│           │   │   └── [1] Node(frek=15,143)
│           │   │       ├── [0] Daun(simbol=112, frek=7,547)
│           │   │       └── [1] Daun(simbol=161, frek=7,596)
│           │   └── [1] Node(frek=30,664)
│           │       ├── [0] Daun(simbol=118, frek=15,155)
│           │       └── [1] Node(frek=15,509)
│           │           ├── [0] Daun(simbol=145, frek=7,709)
│           │           └── [1] Node(frek=7,800)
│           │               ├── [0] Node(frek=3,873)
│           │               │   ├── [0] Daun(simbol=23, frek=1,918)
│           │               │   └── [1] Daun(simbol=236, frek=1,955)
│           │               └── [1] Node(frek=3,927)
│           │                   ├── [0] Node(frek=1,959)
│           │                   │   ├── [0] Daun(simbol=213, frek=965)
│           │                   │   └── [1] Node(frek=994)
│           │                   │       ├── [0] Daun(simbol=220, frek=488)
│           │                   │       └── [1] Daun(simbol=246, frek=506)
│           │                   └── [1] Daun(simbol=203, frek=1,968)
│           └── [1] Node(frek=63,218)
│               ├── [0] Node(frek=31,310)
│               │   ├── [0] Daun(simbol=2, frek=15,546)
│               │   └── [1] Node(frek=15,764)
│               │       ├── [0] Daun(simbol=160, frek=7,871)
│               │       └── [1] Node(frek=7,893)
│               │           ├── [0] Node(frek=3,939)
│               │           │   ├── [0] Daun(simbol=176, frek=1,969)
│               │           │   └── [1] Daun(simbol=95, frek=1,970)
│               │           └── [1] Daun(simbol=242, frek=3,954)
│               └── [1] Node(frek=31,908)
│                   ├── [0] Daun(simbol=128, frek=15,952)
│                   └── [1] Node(frek=15,956)
│                       ├── [0] Daun(simbol=146, frek=7,929)
│                       └── [1] Daun(simbol=240, frek=8,027)
└── [1] Node(frek=636,073)
    ├── [0] Node(frek=276,400)
    │   ├── [0] Node(frek=133,766)
    │   │   ├── [0] Node(frek=65,755)
    │   │   │   ├── [0] Node(frek=32,603)
    │   │   │   │   ├── [0] Node(frek=16,184)
    │   │   │   │   │   ├── [0] Node(frek=8,047)
    │   │   │   │   │   │   ├── [0] Node(frek=4,005)
    │   │   │   │   │   │   │   ├── [0] Daun(simbol=193, frek=1,998)
    │   │   │   │   │   │   │   └── [1] Daun(simbol=22, frek=2,007)
    │   │   │   │   │   │   └── [1] Daun(simbol=105, frek=4,042)
    │   │   │   │   │   └── [1] Node(frek=8,137)
    │   │   │   │   │       ├── [0] Daun(simbol=12, frek=4,048)
    │   │   │   │   │       └── [1] Node(frek=4,089)
    │   │   │   │   │           ├── [0] Daun(simbol=188, frek=2,039)
    │   │   │   │   │           └── [1] Daun(simbol=96, frek=2,050)
    │   │   │   │   └── [1] Node(frek=16,419)
    │   │   │   │       ├── [0] Daun(simbol=158, frek=8,208)
    │   │   │   │       └── [1] Daun(simbol=159, frek=8,211)
    │   │   │   └── [1] Node(frek=33,152)
    │   │   │       ├── [0] Node(frek=16,458)
    │   │   │       │   ├── [0] Node(frek=8,228)
    │   │   │       │   │   ├── [0] Daun(simbol=199, frek=4,107)
    │   │   │       │   │   └── [1] Node(frek=4,121)
    │   │   │       │   │       ├── [0] Daun(simbol=182, frek=2,055)
    │   │   │       │   │       └── [1] Daun(simbol=194, frek=2,066)
    │   │   │       │   └── [1] Daun(simbol=147, frek=8,230)
    │   │   │       └── [1] Node(frek=16,694)
    │   │   │           ├── [0] Daun(simbol=113, frek=8,345)
    │   │   │           └── [1] Node(frek=8,349)
    │   │   │               ├── [0] Node(frek=4,156)
    │   │   │               │   ├── [0] Node(frek=2,077)
    │   │   │               │   │   ├── [0] Node(frek=1,019)
    │   │   │               │   │   │   ├── [0] Daun(simbol=221, frek=508)
    │   │   │               │   │   │   └── [1] Daun(simbol=232, frek=511)
    │   │   │               │   │   └── [1] Daun(simbol=71, frek=1,058)
    │   │   │               │   └── [1] Daun(simbol=97, frek=2,079)
    │   │   │               └── [1] Node(frek=4,193)
    │   │   │                   ├── [0] Daun(simbol=21, frek=2,086)
    │   │   │                   └── [1] Daun(simbol=187, frek=2,107)
    │   │   └── [1] Node(frek=68,011)
    │   │       ├── [0] Node(frek=33,824)
    │   │       │   ├── [0] Node(frek=16,809)
    │   │       │   │   ├── [0] Daun(simbol=157, frek=8,357)
    │   │       │   │   └── [1] Daun(simbol=156, frek=8,452)
    │   │       │   └── [1] Node(frek=17,015)
    │   │       │       ├── [0] Daun(simbol=149, frek=8,507)
    │   │       │       └── [1] Node(frek=8,508)
    │   │       │           ├── [0] Daun(simbol=169, frek=4,206)
    │   │       │           └── [1] Daun(simbol=198, frek=4,302)
    │   │       └── [1] Node(frek=34,187)
    │   │           ├── [0] Node(frek=17,027)
    │   │           │   ├── [0] Daun(simbol=5, frek=8,509)
    │   │           │   └── [1] Daun(simbol=155, frek=8,518)
    │   │           └── [1] Node(frek=17,160)
    │   │               ├── [0] Daun(simbol=154, frek=8,525)
    │   │               └── [1] Daun(simbol=152, frek=8,635)
    │   └── [1] Node(frek=142,634)
    │       ├── [0] Node(frek=69,584)
    │       │   ├── [0] Node(frek=34,701)
    │       │   │   ├── [0] Node(frek=17,335)
    │       │   │   │   ├── [0] Daun(simbol=148, frek=8,660)
    │       │   │   │   └── [1] Node(frek=8,675)
    │       │   │   │       ├── [0] Node(frek=4,315)
    │       │   │   │       │   ├── [0] Daun(simbol=20, frek=2,154)
    │       │   │   │       │   └── [1] Daun(simbol=202, frek=2,161)
    │       │   │   │       └── [1] Node(frek=4,360)
    │       │   │   │           ├── [0] Daun(simbol=243, frek=2,179)
    │       │   │   │           └── [1] Node(frek=2,181)
    │       │   │   │               ├── [0] Node(frek=1,090)
    │       │   │   │               │   ├── [0] Node(frek=533)
    │       │   │   │               │   │   ├── [0] Node(frek=262)
    │       │   │   │               │   │   │   ├── [0] Node(frek=118)
    │       │   │   │               │   │   │   │   ├── [0] Daun(simbol=254, frek=57)
    │       │   │   │               │   │   │   │   └── [1] Daun(simbol=255, frek=61)
    │       │   │   │               │   │   │   └── [1] Node(frek=144)
    │       │   │   │               │   │   │       ├── [0] Daun(simbol=253, frek=62)
    │       │   │   │               │   │   │       └── [1] Daun(simbol=252, frek=82)
    │       │   │   │               │   │   └── [1] Daun(simbol=248, frek=271)
    │       │   │   │               │   └── [1] Daun(simbol=219, frek=557)
    │       │   │   │               └── [1] Daun(simbol=74, frek=1,091)
    │       │   │   └── [1] Node(frek=17,366)
    │       │   │       ├── [0] Daun(simbol=151, frek=8,678)
    │       │   │       └── [1] Daun(simbol=131, frek=8,688)
    │       │   └── [1] Node(frek=34,883)
    │       │       ├── [0] Node(frek=17,410)
    │       │       │   ├── [0] Daun(simbol=150, frek=8,702)
    │       │       │   └── [1] Daun(simbol=153, frek=8,708)
    │       │       └── [1] Daun(simbol=119, frek=17,473)
    │       └── [1] Node(frek=73,050)
    │           ├── [0] Node(frek=35,675)
    │           │   ├── [0] Node(frek=17,609)
    │           │   │   ├── [0] Node(frek=8,771)
    │           │   │   │   ├── [0] Daun(simbol=106, frek=4,378)
    │           │   │   │   └── [1] Node(frek=4,393)
    │           │   │   │       ├── [0] Daun(simbol=175, frek=2,188)
    │           │   │   │       └── [1] Node(frek=2,205)
    │           │   │   │           ├── [0] Daun(simbol=76, frek=1,101)
    │           │   │   │           └── [1] Daun(simbol=70, frek=1,104)
    │           │   │   └── [1] Daun(simbol=114, frek=8,838)
    │           │   └── [1] Node(frek=18,066)
    │           │       ├── [0] Node(frek=8,923)
    │           │       │   ├── [0] Node(frek=4,461)
    │           │       │   │   ├── [0] Daun(simbol=183, frek=2,222)
    │           │       │   │   └── [1] Node(frek=2,239)
    │           │       │   │       ├── [0] Daun(simbol=72, frek=1,110)
    │           │       │   │       └── [1] Daun(simbol=212, frek=1,129)
    │           │       │   └── [1] Daun(simbol=11, frek=4,462)
    │           │       └── [1] Node(frek=9,143)
    │           │           ├── [0] Node(frek=4,529)
    │           │           │   ├── [0] Daun(simbol=184, frek=2,255)
    │           │           │   └── [1] Node(frek=2,274)
    │           │           │       ├── [0] Daun(simbol=68, frek=1,136)
    │           │           │       └── [1] Daun(simbol=77, frek=1,138)
    │           │           └── [1] Node(frek=4,614)
    │           │               ├── [0] Daun(simbol=19, frek=2,306)
    │           │               └── [1] Daun(simbol=185, frek=2,308)
    │           └── [1] Node(frek=37,375)
    │               ├── [0] Daun(simbol=1, frek=18,396)
    │               └── [1] Node(frek=18,979)
    │                   ├── [0] Node(frek=9,339)
    │                   │   ├── [0] Node(frek=4,641)
    │                   │   │   ├── [0] Node(frek=2,310)
    │                   │   │   │   ├── [0] Daun(simbol=73, frek=1,145)
    │                   │   │   │   └── [1] Daun(simbol=69, frek=1,165)
    │                   │   │   └── [1] Node(frek=2,331)
    │                   │   │       ├── [0] Daun(simbol=75, frek=1,165)
    │                   │   │       └── [1] Daun(simbol=79, frek=1,166)
    │                   │   └── [1] Node(frek=4,698)
    │                   │       ├── [0] Node(frek=2,348)
    │                   │       │   ├── [0] Daun(simbol=211, frek=1,173)
    │                   │       │   └── [1] Daun(simbol=78, frek=1,175)
    │                   │       └── [1] Daun(simbol=98, frek=2,350)
    │                   └── [1] Node(frek=9,640)
    │                       ├── [0] Node(frek=4,787)
    │                       │   ├── [0] Node(frek=2,386)
    │                       │   │   ├── [0] Daun(simbol=80, frek=1,180)
    │                       │   │   └── [1] Daun(simbol=66, frek=1,206)
    │                       │   └── [1] Daun(simbol=186, frek=2,401)
    │                       └── [1] Daun(simbol=168, frek=4,853)
    └── [1] Node(frek=359,673)
        ├── [0] Node(frek=165,470)
        │   ├── [0] Node(frek=79,638)
        │   │   ├── [0] Node(frek=39,381)
        │   │   │   ├── [0] Node(frek=19,558)
        │   │   │   │   ├── [0] Node(frek=9,736)
        │   │   │   │   │   ├── [0] Node(frek=4,864)
        │   │   │   │   │   │   ├── [0] Node(frek=2,426)
        │   │   │   │   │   │   │   ├── [0] Daun(simbol=83, frek=1,211)
        │   │   │   │   │   │   │   └── [1] Daun(simbol=65, frek=1,215)
        │   │   │   │   │   │   └── [1] Daun(simbol=195, frek=2,438)
        │   │   │   │   │   └── [1] Daun(simbol=10, frek=4,872)
        │   │   │   │   └── [1] Node(frek=9,822)
        │   │   │   │       ├── [0] Node(frek=4,903)
        │   │   │   │       │   ├── [0] Daun(simbol=201, frek=2,441)
        │   │   │   │       │   └── [1] Node(frek=2,462)
        │   │   │   │       │       ├── [0] Daun(simbol=67, frek=1,221)
        │   │   │   │       │       └── [1] Node(frek=1,241)
        │   │   │   │       │           ├── [0] Daun(simbol=218, frek=605)
        │   │   │   │       │           └── [1] Daun(simbol=233, frek=636)
        │   │   │   │       └── [1] Daun(simbol=107, frek=4,919)
        │   │   │   └── [1] Daun(simbol=120, frek=19,823)
        │   │   └── [1] Node(frek=40,257)
        │   │       ├── [0] Node(frek=20,006)
        │   │       │   ├── [0] Node(frek=9,948)
        │   │       │   │   ├── [0] Node(frek=4,957)
        │   │       │   │   │   ├── [0] Daun(simbol=174, frek=2,477)
        │   │       │   │   │   └── [1] Daun(simbol=99, frek=2,480)
        │   │       │   │   └── [1] Node(frek=4,991)
        │   │       │   │       ├── [0] Node(frek=2,486)
        │   │       │   │       │   ├── [0] Daun(simbol=84, frek=1,242)
        │   │       │   │       │   └── [1] Daun(simbol=81, frek=1,244)
        │   │       │   │       └── [1] Daun(simbol=18, frek=2,505)
        │   │       │   └── [1] Daun(simbol=115, frek=10,058)
        │   │       └── [1] Node(frek=20,251)
        │   │           ├── [0] Daun(simbol=4, frek=10,087)
        │   │           └── [1] Daun(simbol=130, frek=10,164)
        │   └── [1] Node(frek=85,832)
        │       ├── [0] Node(frek=41,390)
        │       │   ├── [0] Daun(simbol=127, frek=20,512)
        │       │   └── [1] Node(frek=20,878)
        │       │       ├── [0] Node(frek=10,314)
        │       │       │   ├── [0] Node(frek=5,089)
        │       │       │   │   ├── [0] Node(frek=2,514)
        │       │       │   │   │   ├── [0] Daun(simbol=85, frek=1,253)
        │       │       │   │   │   └── [1] Daun(simbol=82, frek=1,261)
        │       │       │   │   └── [1] Node(frek=2,575)
        │       │       │   │       ├── [0] Daun(simbol=235, frek=1,267)
        │       │       │   │       └── [1] Daun(simbol=64, frek=1,308)
        │       │       │   └── [1] Daun(simbol=167, frek=5,225)
        │       │       └── [1] Node(frek=10,564)
        │       │           ├── [0] Daun(simbol=108, frek=5,279)
        │       │           └── [1] Node(frek=5,285)
        │       │               ├── [0] Daun(simbol=100, frek=2,642)
        │       │               └── [1] Node(frek=2,643)
        │       │                   ├── [0] Daun(simbol=62, frek=1,319)
        │       │                   └── [1] Node(frek=1,324)
        │       │                       ├── [0] Daun(simbol=217, frek=657)
        │       │                       └── [1] Node(frek=667)
        │       │                           ├── [0] Daun(simbol=227, frek=331)
        │       │                           └── [1] Daun(simbol=228, frek=336)
        │       └── [1] Node(frek=44,442)
        │           ├── [0] Node(frek=21,780)
        │           │   ├── [0] Node(frek=10,770)
        │           │   │   ├── [0] Node(frek=5,356)
        │           │   │   │   ├── [0] Node(frek=2,661)
        │           │   │   │   │   ├── [0] Daun(simbol=244, frek=1,329)
        │           │   │   │   │   └── [1] Daun(simbol=86, frek=1,332)
        │           │   │   │   └── [1] Node(frek=2,695)
        │           │   │   │       ├── [0] Daun(simbol=210, frek=1,343)
        │           │   │   │       └── [1] Daun(simbol=63, frek=1,352)
        │           │   │   └── [1] Node(frek=5,414)
        │           │   │       ├── [0] Daun(simbol=17, frek=2,701)
        │           │   │       └── [1] Node(frek=2,713)
        │           │   │           ├── [0] Daun(simbol=87, frek=1,355)
        │           │   │           └── [1] Daun(simbol=60, frek=1,358)
        │           │   └── [1] Node(frek=11,010)
        │           │       ├── [0] Daun(simbol=9, frek=5,425)
        │           │       └── [1] Node(frek=5,585)
        │           │           ├── [0] Daun(simbol=173, frek=2,780)
        │           │           └── [1] Node(frek=2,805)
        │           │               ├── [0] Daun(simbol=59, frek=1,399)
        │           │               └── [1] Daun(simbol=58, frek=1,406)
        │           └── [1] Node(frek=22,662)
        │               ├── [0] Daun(simbol=116, frek=11,304)
        │               └── [1] Node(frek=11,358)
        │                   ├── [0] Daun(simbol=109, frek=5,672)
        │                   └── [1] Node(frek=5,686)
        │                       ├── [0] Daun(simbol=196, frek=2,839)
        │                       └── [1] Node(frek=2,847)
        │                           ├── [0] Daun(simbol=61, frek=1,414)
        │                           └── [1] Daun(simbol=209, frek=1,433)
        └── [1] Node(frek=194,203)
            ├── [0] Node(frek=93,899)
            │   ├── [0] Node(frek=46,272)
            │   │   ├── [0] Daun(simbol=121, frek=22,922)
            │   │   └── [1] Node(frek=23,350)
            │   │       ├── [0] Node(frek=11,576)
            │   │       │   ├── [0] Node(frek=5,753)
            │   │       │   │   ├── [0] Node(frek=2,874)
            │   │       │   │   │   ├── [0] Daun(simbol=57, frek=1,437)
            │   │       │   │   │   └── [1] Node(frek=1,437)
            │   │       │   │   │       ├── [0] Node(frek=708)
            │   │       │   │   │       │   ├── [0] Daun(simbol=229, frek=352)
            │   │       │   │   │       │   └── [1] Daun(simbol=247, frek=356)
            │   │       │   │   │       └── [1] Node(frek=729)
            │   │       │   │   │           ├── [0] Daun(simbol=226, frek=359)
            │   │       │   │   │           └── [1] Daun(simbol=230, frek=370)
            │   │       │   │   └── [1] Daun(simbol=101, frek=2,879)
            │   │       │   └── [1] Daun(simbol=8, frek=5,823)
            │   │       └── [1] Node(frek=11,774)
            │   │           ├── [0] Daun(simbol=166, frek=5,883)
            │   │           └── [1] Daun(simbol=165, frek=5,891)
            │   └── [1] Node(frek=47,627)
            │       ├── [0] Daun(simbol=0, frek=23,539)
            │       └── [1] Daun(simbol=126, frek=24,088)
            └── [1] Node(frek=100,304)
                ├── [0] Node(frek=49,263)
                │   ├── [0] Node(frek=24,238)
                │   │   ├── [0] Node(frek=11,949)
                │   │   │   ├── [0] Node(frek=5,959)
                │   │   │   │   ├── [0] Node(frek=2,942)
                │   │   │   │   │   ├── [0] Daun(simbol=88, frek=1,438)
                │   │   │   │   │   └── [1] Daun(simbol=208, frek=1,504)
                │   │   │   │   └── [1] Daun(simbol=16, frek=3,017)
                │   │   │   └── [1] Daun(simbol=238, frek=5,990)
                │   │   └── [1] Node(frek=12,289)
                │   │       ├── [0] Node(frek=6,087)
                │   │       │   ├── [0] Node(frek=3,035)
                │   │       │   │   ├── [0] Daun(simbol=90, frek=1,517)
                │   │       │   │   └── [1] Daun(simbol=56, frek=1,518)
                │   │       │   └── [1] Node(frek=3,052)
                │   │       │       ├── [0] Node(frek=1,520)
                │   │       │       │   ├── [0] Node(frek=757)
                │   │       │       │   │   ├── [0] Daun(simbol=225, frek=373)
                │   │       │       │   │   └── [1] Daun(simbol=224, frek=384)
                │   │       │       │   └── [1] Daun(simbol=216, frek=763)
                │   │       │       └── [1] Daun(simbol=89, frek=1,532)
                │   │       └── [1] Daun(simbol=110, frek=6,202)
                │   └── [1] Node(frek=25,025)
                │       ├── [0] Daun(simbol=129, frek=12,476)
                │       └── [1] Node(frek=12,549)
                │           ├── [0] Node(frek=6,232)
                │           │   ├── [0] Node(frek=3,096)
                │           │   │   ├── [0] Daun(simbol=55, frek=1,533)
                │           │   │   └── [1] Node(frek=1,563)
                │           │   │       ├── [0] Daun(simbol=245, frek=774)
                │           │   │       └── [1] Node(frek=789)
                │           │   │           ├── [0] Node(frek=393)
                │           │   │           │   ├── [0] Daun(simbol=249, frek=189)
                │           │   │           │   └── [1] Node(frek=204)
                │           │   │           │       ├── [0] Daun(simbol=251, frek=95)
                │           │   │           │       └── [1] Daun(simbol=250, frek=109)
                │           │   │           └── [1] Daun(simbol=223, frek=396)
                │           │   └── [1] Daun(simbol=172, frek=3,136)
                │           └── [1] Daun(simbol=136, frek=6,317)
                └── [1] Node(frek=51,041)
                    ├── [0] Node(frek=25,303)
                    │   ├── [0] Daun(simbol=3, frek=12,603)
                    │   └── [1] Node(frek=12,700)
                    │       ├── [0] Node(frek=6,346)
                    │       │   ├── [0] Node(frek=3,167)
                    │       │   │   ├── [0] Daun(simbol=206, frek=1,575)
                    │       │   │   └── [1] Daun(simbol=46, frek=1,592)
                    │       │   └── [1] Daun(simbol=15, frek=3,179)
                    │       └── [1] Daun(simbol=164, frek=6,354)
                    └── [1] Node(frek=25,738)
                        ├── [0] Node(frek=12,791)
                        │   ├── [0] Daun(simbol=137, frek=6,392)
                        │   └── [1] Daun(simbol=135, frek=6,399)
                        └── [1] Node(frek=12,947)
                            ├── [0] Node(frek=6,461)
                            │   ├── [0] Daun(simbol=102, frek=3,230)
                            │   └── [1] Daun(simbol=14, frek=3,231)
                            └── [1] Node(frek=6,486)
                                ├── [0] Node(frek=3,233)
                                │   ├── [0] Daun(simbol=49, frek=1,614)
                                │   └── [1] Daun(simbol=207, frek=1,619)
                                └── [1] Node(frek=3,253)
                                    ├── [0] Daun(simbol=50, frek=1,620)
                                    └── [1] Daun(simbol=53, frek=1,633)
```

</details>

#### Kanal 2 (Blue)

Ringkasan 4 level teratas dari akar:

```text
Node(frek=1,091,840)
├── [0] Node(frek=450,784)
│   ├── [0] Node(frek=205,047)
│   │   ├── [0] Node(frek=100,176) ...
│   │   └── [1] Node(frek=104,871) ...
│   └── [1] Node(frek=245,737)
│       ├── [0] Node(frek=116,554) ...
│       └── [1] Node(frek=129,183) ...
└── [1] Node(frek=641,056)
    ├── [0] Node(frek=290,320)
    │   ├── [0] Node(frek=140,527) ...
    │   └── [1] Node(frek=149,793) ...
    └── [1] Node(frek=350,736)
        ├── [0] Node(frek=165,914) ...
        └── [1] Node(frek=184,822) ...
```

<details>
<summary>Tree Biner Lengkap Kanal 2 (Blue) (256 daun)</summary>

```text
Node(frek=1,091,840)
├── [0] Node(frek=450,784)
│   ├── [0] Node(frek=205,047)
│   │   ├── [0] Node(frek=100,176)
│   │   │   ├── [0] Node(frek=49,249)
│   │   │   │   ├── [0] Daun(simbol=101, frek=24,466)
│   │   │   │   └── [1] Node(frek=24,783)
│   │   │   │       ├── [0] Node(frek=12,338)
│   │   │   │       │   ├── [0] Daun(simbol=144, frek=6,156)
│   │   │   │       │   └── [1] Daun(simbol=142, frek=6,182)
│   │   │   │       └── [1] Node(frek=12,445)
│   │   │   │           ├── [0] Daun(simbol=145, frek=6,214)
│   │   │   │           └── [1] Node(frek=6,231)
│   │   │   │               ├── [0] Node(frek=3,095)
│   │   │   │               │   ├── [0] Node(frek=1,506)
│   │   │   │               │   │   ├── [0] Daun(simbol=228, frek=745)
│   │   │   │               │   │   └── [1] Daun(simbol=220, frek=761)
│   │   │   │               │   └── [1] Daun(simbol=160, frek=1,589)
│   │   │   │               └── [1] Daun(simbol=74, frek=3,136)
│   │   │   └── [1] Node(frek=50,927)
│   │   │       ├── [0] Node(frek=25,347)
│   │   │       │   ├── [0] Node(frek=12,592)
│   │   │       │   │   ├── [0] Daun(simbol=143, frek=6,238)
│   │   │       │   │   └── [1] Daun(simbol=85, frek=6,354)
│   │   │       │   └── [1] Daun(simbol=106, frek=12,755)
│   │   │       └── [1] Daun(simbol=99, frek=25,580)
│   │   └── [1] Node(frek=104,871)
│   │       ├── [0] Node(frek=51,656)
│   │       │   ├── [0] Daun(simbol=100, frek=25,813)
│   │       │   └── [1] Node(frek=25,843)
│   │       │       ├── [0] Node(frek=12,846)
│   │       │       │   ├── [0] Daun(simbol=7, frek=6,374)
│   │       │       │   └── [1] Node(frek=6,472)
│   │       │       │       ├── [0] Daun(simbol=14, frek=3,197)
│   │       │       │       └── [1] Daun(simbol=241, frek=3,275)
│   │       │       └── [1] Daun(simbol=93, frek=12,997)
│   │       └── [1] Node(frek=53,215)
│   │           ├── [0] Node(frek=26,292)
│   │           │   ├── [0] Node(frek=13,046)
│   │           │   │   ├── [0] Daun(simbol=237, frek=6,506)
│   │           │   │   └── [1] Daun(simbol=110, frek=6,540)
│   │           │   └── [1] Node(frek=13,246)
│   │           │       ├── [0] Node(frek=6,582)
│   │           │       │   ├── [0] Node(frek=3,280)
│   │           │       │   │   ├── [0] Node(frek=1,592)
│   │           │       │   │   │   ├── [0] Node(frek=766)
│   │           │       │   │   │   │   ├── [0] Node(frek=333)
│   │           │       │   │   │   │   │   ├── [0] Daun(simbol=255, frek=161)
│   │           │       │   │   │   │   │   └── [1] Node(frek=172)
│   │           │       │   │   │   │   │       ├── [0] Daun(simbol=253, frek=74)
│   │           │       │   │   │   │   │       └── [1] Daun(simbol=251, frek=98)
│   │           │       │   │   │   │   └── [1] Node(frek=433)
│   │           │       │   │   │   │       ├── [0] Daun(simbol=249, frek=196)
│   │           │       │   │   │   │       └── [1] Daun(simbol=248, frek=237)
│   │           │       │   │   │   └── [1] Daun(simbol=244, frek=826)
│   │           │       │   │   └── [1] Daun(simbol=186, frek=1,688)
│   │           │       │   └── [1] Daun(simbol=75, frek=3,302)
│   │           │       └── [1] Daun(simbol=236, frek=6,664)
│   │           └── [1] Node(frek=26,923)
│   │               ├── [0] Daun(simbol=2, frek=13,457)
│   │               └── [1] Node(frek=13,466)
│   │                   ├── [0] Node(frek=6,730)
│   │                   │   ├── [0] Daun(simbol=13, frek=3,329)
│   │                   │   └── [1] Daun(simbol=154, frek=3,401)
│   │                   └── [1] Daun(simbol=239, frek=6,736)
│   └── [1] Node(frek=245,737)
│       ├── [0] Node(frek=116,554)
│       │   ├── [0] Node(frek=56,799)
│       │   │   ├── [0] Node(frek=27,914)
│       │   │   │   ├── [0] Node(frek=13,776)
│       │   │   │   │   ├── [0] Daun(simbol=86, frek=6,784)
│       │   │   │   │   └── [1] Node(frek=6,992)
│       │   │   │   │       ├── [0] Node(frek=3,463)
│       │   │   │   │       │   ├── [0] Daun(simbol=159, frek=1,723)
│       │   │   │   │       │   └── [1] Daun(simbol=211, frek=1,740)
│       │   │   │   │       └── [1] Daun(simbol=12, frek=3,529)
│       │   │   │   └── [1] Node(frek=14,138)
│       │   │   │       ├── [0] Daun(simbol=6, frek=7,027)
│       │   │   │       └── [1] Node(frek=7,111)
│       │   │   │           ├── [0] Daun(simbol=76, frek=3,552)
│       │   │   │           └── [1] Node(frek=3,559)
│       │   │   │               ├── [0] Daun(simbol=214, frek=1,771)
│       │   │   │               └── [1] Daun(simbol=215, frek=1,788)
│       │   │   └── [1] Node(frek=28,885)
│       │   │       ├── [0] Daun(simbol=1, frek=14,367)
│       │   │       └── [1] Node(frek=14,518)
│       │   │           ├── [0] Node(frek=7,212)
│       │   │           │   ├── [0] Node(frek=3,587)
│       │   │           │   │   ├── [0] Daun(simbol=210, frek=1,789)
│       │   │           │   │   └── [1] Daun(simbol=187, frek=1,798)
│       │   │           │   └── [1] Node(frek=3,625)
│       │   │           │       ├── [0] Node(frek=1,799)
│       │   │           │       │   ├── [0] Daun(simbol=219, frek=880)
│       │   │           │       │   └── [1] Daun(simbol=218, frek=919)
│       │   │           │       └── [1] Daun(simbol=26, frek=1,826)
│       │   │           └── [1] Node(frek=7,306)
│       │   │               ├── [0] Daun(simbol=233, frek=3,650)
│       │   │               └── [1] Daun(simbol=77, frek=3,656)
│       │   └── [1] Node(frek=59,755)
│       │       ├── [0] Node(frek=29,601)
│       │       │   ├── [0] Node(frek=14,679)
│       │       │   │   ├── [0] Daun(simbol=87, frek=7,336)
│       │       │   │   └── [1] Node(frek=7,343)
│       │       │   │       ├── [0] Node(frek=3,667)
│       │       │   │       │   ├── [0] Daun(simbol=28, frek=1,828)
│       │       │   │       │   └── [1] Daun(simbol=27, frek=1,839)
│       │       │   │       └── [1] Daun(simbol=153, frek=3,676)
│       │       │   └── [1] Daun(simbol=94, frek=14,922)
│       │       └── [1] Node(frek=30,154)
│       │           ├── [0] Node(frek=14,953)
│       │           │   ├── [0] Node(frek=7,465)
│       │           │   │   ├── [0] Node(frek=3,695)
│       │           │   │   │   ├── [0] Daun(simbol=29, frek=1,843)
│       │           │   │   │   └── [1] Daun(simbol=212, frek=1,852)
│       │           │   │   └── [1] Node(frek=3,770)
│       │           │   │       ├── [0] Daun(simbol=30, frek=1,879)
│       │           │   │       └── [1] Node(frek=1,891)
│       │           │   │           ├── [0] Daun(simbol=229, frek=943)
│       │           │   │           └── [1] Daun(simbol=180, frek=948)
│       │           │   └── [1] Daun(simbol=109, frek=7,488)
│       │           └── [1] Daun(simbol=105, frek=15,201)
│       └── [1] Node(frek=129,183)
│           ├── [0] Node(frek=62,689)
│           │   ├── [0] Node(frek=30,837)
│           │   │   ├── [0] Node(frek=15,272)
│           │   │   │   ├── [0] Node(frek=7,586)
│           │   │   │   │   ├── [0] Daun(simbol=11, frek=3,789)
│           │   │   │   │   └── [1] Node(frek=3,797)
│           │   │   │   │       ├── [0] Daun(simbol=213, frek=1,896)
│           │   │   │   │       └── [1] Daun(simbol=209, frek=1,901)
│           │   │   │   └── [1] Node(frek=7,686)
│           │   │   │       ├── [0] Node(frek=3,836)
│           │   │   │       │   ├── [0] Daun(simbol=25, frek=1,902)
│           │   │   │       │   └── [1] Node(frek=1,934)
│           │   │   │       │       ├── [0] Daun(simbol=177, frek=960)
│           │   │   │       │       └── [1] Daun(simbol=179, frek=974)
│           │   │   │       └── [1] Daun(simbol=78, frek=3,850)
│           │   │   └── [1] Node(frek=15,565)
│           │   │       ├── [0] Daun(simbol=238, frek=7,765)
│           │   │       └── [1] Node(frek=7,800)
│           │   │           ├── [0] Node(frek=3,890)
│           │   │           │   ├── [0] Daun(simbol=206, frek=1,944)
│           │   │           │   └── [1] Daun(simbol=205, frek=1,946)
│           │   │           └── [1] Node(frek=3,910)
│           │   │               ├── [0] Daun(simbol=188, frek=1,954)
│           │   │               └── [1] Daun(simbol=32, frek=1,956)
│           │   └── [1] Node(frek=31,852)
│           │       ├── [0] Node(frek=15,834)
│           │       │   ├── [0] Node(frek=7,868)
│           │       │   │   ├── [0] Node(frek=3,927)
│           │       │   │   │   ├── [0] Node(frek=1,960)
│           │       │   │   │   │   ├── [0] Daun(simbol=178, frek=975)
│           │       │   │   │   │   └── [1] Daun(simbol=181, frek=985)
│           │       │   │   │   └── [1] Daun(simbol=48, frek=1,967)
│           │       │   │   └── [1] Node(frek=3,941)
│           │       │   │       ├── [0] Daun(simbol=33, frek=1,968)
│           │       │   │       └── [1] Daun(simbol=49, frek=1,973)
│           │       │   └── [1] Daun(simbol=88, frek=7,966)
│           │       └── [1] Node(frek=16,018)
│           │           ├── [0] Node(frek=7,967)
│           │           │   ├── [0] Node(frek=3,977)
│           │           │   │   ├── [0] Daun(simbol=34, frek=1,988)
│           │           │   │   └── [1] Daun(simbol=50, frek=1,989)
│           │           │   └── [1] Node(frek=3,990)
│           │           │       ├── [0] Daun(simbol=31, frek=1,990)
│           │           │       └── [1] Daun(simbol=204, frek=2,000)
│           │           └── [1] Node(frek=8,051)
│           │               ├── [0] Node(frek=4,016)
│           │               │   ├── [0] Daun(simbol=201, frek=2,003)
│           │               │   └── [1] Daun(simbol=53, frek=2,013)
│           │               └── [1] Daun(simbol=152, frek=4,035)
│           └── [1] Node(frek=66,494)
│               ├── [0] Node(frek=32,715)
│               │   ├── [0] Node(frek=16,201)
│               │   │   ├── [0] Node(frek=8,094)
│               │   │   │   ├── [0] Node(frek=4,039)
│               │   │   │   │   ├── [0] Daun(simbol=207, frek=2,017)
│               │   │   │   │   └── [1] Daun(simbol=35, frek=2,022)
│               │   │   │   └── [1] Node(frek=4,055)
│               │   │   │       ├── [0] Daun(simbol=208, frek=2,024)
│               │   │   │       └── [1] Node(frek=2,031)
│               │   │   │           ├── [0] Daun(simbol=176, frek=1,014)
│               │   │   │           └── [1] Daun(simbol=175, frek=1,017)
│               │   │   └── [1] Daun(simbol=5, frek=8,107)
│               │   └── [1] Node(frek=16,514)
│               │       ├── [0] Node(frek=8,199)
│               │       │   ├── [0] Node(frek=4,093)
│               │       │   │   ├── [0] Daun(simbol=47, frek=2,041)
│               │       │   │   └── [1] Daun(simbol=158, frek=2,052)
│               │       │   └── [1] Node(frek=4,106)
│               │       │       ├── [0] Daun(simbol=52, frek=2,053)
│               │       │       └── [1] Daun(simbol=242, frek=2,053)
│               │       └── [1] Node(frek=8,315)
│               │           ├── [0] Node(frek=4,156)
│               │           │   ├── [0] Node(frek=2,077)
│               │           │   │   ├── [0] Daun(simbol=174, frek=1,023)
│               │           │   │   └── [1] Daun(simbol=173, frek=1,054)
│               │           │   └── [1] Daun(simbol=23, frek=2,079)
│               │           └── [1] Node(frek=4,159)
│               │               ├── [0] Daun(simbol=202, frek=2,079)
│               │               └── [1] Daun(simbol=24, frek=2,080)
│               └── [1] Node(frek=33,779)
│                   ├── [0] Node(frek=16,771)
│                   │   ├── [0] Node(frek=8,366)
│                   │   │   ├── [0] Node(frek=4,175)
│                   │   │   │   ├── [0] Daun(simbol=190, frek=2,082)
│                   │   │   │   └── [1] Daun(simbol=189, frek=2,093)
│                   │   │   └── [1] Node(frek=4,191)
│                   │   │       ├── [0] Daun(simbol=203, frek=2,094)
│                   │   │       └── [1] Daun(simbol=59, frek=2,097)
│                   │   └── [1] Node(frek=8,405)
│                   │       ├── [0] Daun(simbol=79, frek=4,195)
│                   │       └── [1] Node(frek=4,210)
│                   │           ├── [0] Daun(simbol=36, frek=2,101)
│                   │           └── [1] Daun(simbol=51, frek=2,109)
│                   └── [1] Daun(simbol=95, frek=17,008)
└── [1] Node(frek=641,056)
    ├── [0] Node(frek=290,320)
    │   ├── [0] Node(frek=140,527)
    │   │   ├── [0] Node(frek=69,410)
    │   │   │   ├── [0] Node(frek=34,307)
    │   │   │   │   ├── [0] Node(frek=17,021)
    │   │   │   │   │   ├── [0] Node(frek=8,488)
    │   │   │   │   │   │   ├── [0] Node(frek=4,241)
    │   │   │   │   │   │   │   ├── [0] Daun(simbol=44, frek=2,116)
    │   │   │   │   │   │   │   └── [1] Daun(simbol=42, frek=2,125)
    │   │   │   │   │   │   └── [1] Daun(simbol=10, frek=4,247)
    │   │   │   │   │   └── [1] Node(frek=8,533)
    │   │   │   │   │       ├── [0] Node(frek=4,260)
    │   │   │   │   │       │   ├── [0] Daun(simbol=38, frek=2,126)
    │   │   │   │   │       │   └── [1] Daun(simbol=200, frek=2,134)
    │   │   │   │   │       └── [1] Node(frek=4,273)
    │   │   │   │   │           ├── [0] Daun(simbol=55, frek=2,136)
    │   │   │   │   │           └── [1] Daun(simbol=45, frek=2,137)
    │   │   │   │   └── [1] Node(frek=17,286)
    │   │   │   │       ├── [0] Node(frek=8,622)
    │   │   │   │       │   ├── [0] Node(frek=4,279)
    │   │   │   │       │   │   ├── [0] Daun(simbol=43, frek=2,139)
    │   │   │   │       │   │   └── [1] Node(frek=2,140)
    │   │   │   │       │   │       ├── [0] Node(frek=1,061)
    │   │   │   │       │   │       │   ├── [0] Daun(simbol=246, frek=491)
    │   │   │   │       │   │       │   └── [1] Node(frek=570)
    │   │   │   │       │   │       │       ├── [0] Node(frek=249)
    │   │   │   │       │   │       │       │   ├── [0] Node(frek=122)
    │   │   │   │       │   │       │       │   │   ├── [0] Daun(simbol=254, frek=50)
    │   │   │   │       │   │       │       │   │   └── [1] Daun(simbol=252, frek=72)
    │   │   │   │       │   │       │       │   └── [1] Daun(simbol=250, frek=127)
    │   │   │   │       │   │       │       └── [1] Daun(simbol=247, frek=321)
    │   │   │   │       │   │       └── [1] Daun(simbol=182, frek=1,079)
    │   │   │   │       │   └── [1] Node(frek=4,343)
    │   │   │   │       │       ├── [0] Node(frek=2,167)
    │   │   │   │       │       │   ├── [0] Daun(simbol=166, frek=1,081)
    │   │   │   │       │       │   └── [1] Daun(simbol=230, frek=1,086)
    │   │   │   │       │       └── [1] Daun(simbol=40, frek=2,176)
    │   │   │   │       └── [1] Daun(simbol=89, frek=8,664)
    │   │   │   └── [1] Node(frek=35,103)
    │   │   │       ├── [0] Node(frek=17,425)
    │   │   │       │   ├── [0] Daun(simbol=108, frek=8,703)
    │   │   │       │   └── [1] Node(frek=8,722)
    │   │   │       │       ├── [0] Node(frek=4,356)
    │   │   │       │       │   ├── [0] Daun(simbol=232, frek=2,176)
    │   │   │       │       │   └── [1] Daun(simbol=199, frek=2,180)
    │   │   │       │       └── [1] Node(frek=4,366)
    │   │   │       │           ├── [0] Daun(simbol=22, frek=2,183)
    │   │   │       │           └── [1] Daun(simbol=54, frek=2,183)
    │   │   │       └── [1] Node(frek=17,678)
    │   │   │           ├── [0] Node(frek=8,801)
    │   │   │           │   ├── [0] Daun(simbol=80, frek=4,381)
    │   │   │           │   └── [1] Node(frek=4,420)
    │   │   │           │       ├── [0] Daun(simbol=39, frek=2,210)
    │   │   │           │       └── [1] Daun(simbol=41, frek=2,210)
    │   │   │           └── [1] Node(frek=8,877)
    │   │   │               ├── [0] Daun(simbol=118, frek=4,437)
    │   │   │               └── [1] Node(frek=4,440)
    │   │   │                   ├── [0] Node(frek=2,212)
    │   │   │                   │   ├── [0] Daun(simbol=172, frek=1,103)
    │   │   │                   │   └── [1] Daun(simbol=167, frek=1,109)
    │   │   │                   └── [1] Daun(simbol=46, frek=2,228)
    │   │   └── [1] Node(frek=71,117)
    │   │       ├── [0] Daun(simbol=0, frek=35,273)
    │   │       └── [1] Node(frek=35,844)
    │   │           ├── [0] Node(frek=17,872)
    │   │           │   ├── [0] Node(frek=8,917)
    │   │           │   │   ├── [0] Daun(simbol=151, frek=4,456)
    │   │           │   │   └── [1] Daun(simbol=119, frek=4,461)
    │   │           │   └── [1] Node(frek=8,955)
    │   │           │       ├── [0] Node(frek=4,467)
    │   │           │       │   ├── [0] Daun(simbol=57, frek=2,231)
    │   │           │       │   └── [1] Daun(simbol=56, frek=2,236)
    │   │           │       └── [1] Daun(simbol=117, frek=4,488)
    │   │           └── [1] Daun(simbol=104, frek=17,972)
    │   └── [1] Node(frek=149,793)
    │       ├── [0] Node(frek=73,895)
    │       │   ├── [0] Node(frek=36,500)
    │       │   │   ├── [0] Node(frek=18,126)
    │       │   │   │   ├── [0] Node(frek=9,002)
    │       │   │   │   │   ├── [0] Node(frek=4,490)
    │       │   │   │   │   │   ├── [0] Daun(simbol=60, frek=2,244)
    │       │   │   │   │   │   └── [1] Node(frek=2,246)
    │       │   │   │   │   │       ├── [0] Daun(simbol=171, frek=1,120)
    │       │   │   │   │   │       └── [1] Daun(simbol=168, frek=1,126)
    │       │   │   │   │   └── [1] Node(frek=4,512)
    │       │   │   │   │       ├── [0] Daun(simbol=37, frek=2,251)
    │       │   │   │   │       └── [1] Node(frek=2,261)
    │       │   │   │   │           ├── [0] Daun(simbol=169, frek=1,129)
    │       │   │   │   │           └── [1] Daun(simbol=170, frek=1,132)
    │       │   │   │   └── [1] Daun(simbol=90, frek=9,124)
    │       │   │   └── [1] Node(frek=18,374)
    │       │   │       ├── [0] Node(frek=9,142)
    │       │   │       │   ├── [0] Node(frek=4,547)
    │       │   │       │   │   ├── [0] Daun(simbol=58, frek=2,273)
    │       │   │       │   │   └── [1] Daun(simbol=191, frek=2,274)
    │       │   │       │   └── [1] Node(frek=4,595)
    │       │   │       │       ├── [0] Daun(simbol=61, frek=2,290)
    │       │   │       │       └── [1] Daun(simbol=21, frek=2,305)
    │       │   │       └── [1] Node(frek=9,232)
    │       │   │           ├── [0] Daun(simbol=126, frek=4,605)
    │       │   │           └── [1] Daun(simbol=124, frek=4,627)
    │       │   └── [1] Node(frek=37,395)
    │       │       ├── [0] Node(frek=18,602)
    │       │       │   ├── [0] Node(frek=9,268)
    │       │       │   │   ├── [0] Daun(simbol=240, frek=4,628)
    │       │       │   │   └── [1] Node(frek=4,640)
    │       │       │   │       ├── [0] Node(frek=2,318)
    │       │       │   │       │   ├── [0] Daun(simbol=164, frek=1,157)
    │       │       │   │       │   └── [1] Daun(simbol=165, frek=1,161)
    │       │       │   │       └── [1] Daun(simbol=62, frek=2,322)
    │       │       │   └── [1] Node(frek=9,334)
    │       │       │       ├── [0] Daun(simbol=121, frek=4,660)
    │       │       │       └── [1] Daun(simbol=120, frek=4,674)
    │       │       └── [1] Node(frek=18,793)
    │       │           ├── [0] Node(frek=9,380)
    │       │           │   ├── [0] Daun(simbol=115, frek=4,685)
    │       │           │   └── [1] Daun(simbol=122, frek=4,695)
    │       │           └── [1] Node(frek=9,413)
    │       │               ├── [0] Node(frek=4,701)
    │       │               │   ├── [0] Daun(simbol=20, frek=2,347)
    │       │               │   └── [1] Daun(simbol=192, frek=2,354)
    │       │               └── [1] Daun(simbol=116, frek=4,712)
    │       └── [1] Node(frek=75,898)
    │           ├── [0] Node(frek=37,777)
    │           │   ├── [0] Node(frek=18,861)
    │           │   │   ├── [0] Daun(simbol=4, frek=9,428)
    │           │   │   └── [1] Node(frek=9,433)
    │           │   │       ├── [0] Daun(simbol=127, frek=4,715)
    │           │   │       └── [1] Daun(simbol=123, frek=4,718)
    │           │   └── [1] Daun(simbol=96, frek=18,916)
    │           └── [1] Node(frek=38,121)
    │               ├── [0] Node(frek=18,944)
    │               │   ├── [0] Node(frek=9,447)
    │               │   │   ├── [0] Daun(simbol=9, frek=4,719)
    │               │   │   └── [1] Daun(simbol=234, frek=4,728)
    │               │   └── [1] Node(frek=9,497)
    │               │       ├── [0] Node(frek=4,733)
    │               │       │   ├── [0] Daun(simbol=63, frek=2,360)
    │               │       │   └── [1] Node(frek=2,373)
    │               │       │       ├── [0] Node(frek=1,186)
    │               │       │       │   ├── [0] Daun(simbol=224, frek=589)
    │               │       │       │   └── [1] Daun(simbol=225, frek=597)
    │               │       │       └── [1] Daun(simbol=163, frek=1,187)
    │               │       └── [1] Daun(simbol=81, frek=4,764)
    │               └── [1] Node(frek=19,177)
    │                   ├── [0] Node(frek=9,566)
    │                   │   ├── [0] Daun(simbol=129, frek=4,780)
    │                   │   └── [1] Node(frek=4,786)
    │                   │       ├── [0] Daun(simbol=65, frek=2,378)
    │                   │       └── [1] Node(frek=2,408)
    │                   │           ├── [0] Daun(simbol=183, frek=1,192)
    │                   │           └── [1] Node(frek=1,216)
    │                   │               ├── [0] Daun(simbol=245, frek=607)
    │                   │               └── [1] Daun(simbol=223, frek=609)
    │                   └── [1] Node(frek=9,611)
    │                       ├── [0] Daun(simbol=114, frek=4,795)
    │                       └── [1] Daun(simbol=128, frek=4,816)
    └── [1] Node(frek=350,736)
        ├── [0] Node(frek=165,914)
        │   ├── [0] Node(frek=80,981)
        │   │   ├── [0] Node(frek=39,651)
        │   │   │   ├── [0] Node(frek=19,640)
        │   │   │   │   ├── [0] Node(frek=9,751)
        │   │   │   │   │   ├── [0] Daun(simbol=125, frek=4,839)
        │   │   │   │   │   └── [1] Node(frek=4,912)
        │   │   │   │   │       ├── [0] Daun(simbol=157, frek=2,444)
        │   │   │   │   │       └── [1] Daun(simbol=67, frek=2,468)
        │   │   │   │   └── [1] Node(frek=9,889)
        │   │   │   │       ├── [0] Daun(simbol=82, frek=4,932)
        │   │   │   │       └── [1] Daun(simbol=150, frek=4,957)
        │   │   │   └── [1] Node(frek=20,011)
        │   │   │       ├── [0] Node(frek=9,942)
        │   │   │       │   ├── [0] Node(frek=4,961)
        │   │   │       │   │   ├── [0] Daun(simbol=64, frek=2,476)
        │   │   │       │   │   └── [1] Daun(simbol=68, frek=2,485)
        │   │   │       │   └── [1] Daun(simbol=130, frek=4,981)
        │   │   │       └── [1] Node(frek=10,069)
        │   │   │           ├── [0] Node(frek=5,006)
        │   │   │           │   ├── [0] Daun(simbol=19, frek=2,498)
        │   │   │           │   └── [1] Daun(simbol=69, frek=2,508)
        │   │   │           └── [1] Daun(simbol=131, frek=5,063)
        │   │   └── [1] Node(frek=41,330)
        │   │       ├── [0] Node(frek=20,520)
        │   │       │   ├── [0] Node(frek=10,209)
        │   │       │   │   ├── [0] Daun(simbol=113, frek=5,103)
        │   │       │   │   └── [1] Node(frek=5,106)
        │   │       │   │       ├── [0] Daun(simbol=198, frek=2,539)
        │   │       │   │       └── [1] Node(frek=2,567)
        │   │       │   │           ├── [0] Daun(simbol=184, frek=1,277)
        │   │       │   │           └── [1] Daun(simbol=217, frek=1,290)
        │   │       │   └── [1] Node(frek=10,311)
        │   │       │       ├── [0] Daun(simbol=132, frek=5,141)
        │   │       │       └── [1] Node(frek=5,170)
        │   │       │           ├── [0] Daun(simbol=70, frek=2,570)
        │   │       │           └── [1] Node(frek=2,600)
        │   │       │               ├── [0] Node(frek=1,293)
        │   │       │               │   ├── [0] Daun(simbol=226, frek=631)
        │   │       │               │   └── [1] Daun(simbol=221, frek=662)
        │   │       │               └── [1] Daun(simbol=243, frek=1,307)
        │   │       └── [1] Node(frek=20,810)
        │   │           ├── [0] Node(frek=10,384)
        │   │           │   ├── [0] Daun(simbol=133, frek=5,186)
        │   │           │   └── [1] Daun(simbol=235, frek=5,198)
        │   │           └── [1] Node(frek=10,426)
        │   │               ├── [0] Daun(simbol=149, frek=5,205)
        │   │               └── [1] Daun(simbol=134, frek=5,221)
        │   └── [1] Node(frek=84,933)
        │       ├── [0] Node(frek=42,186)
        │       │   ├── [0] Node(frek=21,032)
        │       │   │   ├── [0] Node(frek=10,510)
        │       │   │   │   ├── [0] Node(frek=5,229)
        │       │   │   │   │   ├── [0] Daun(simbol=193, frek=2,608)
        │       │   │   │   │   └── [1] Daun(simbol=66, frek=2,621)
        │       │   │   │   └── [1] Node(frek=5,281)
        │       │   │   │       ├── [0] Daun(simbol=194, frek=2,626)
        │       │   │   │       └── [1] Daun(simbol=156, frek=2,655)
        │       │   │   └── [1] Daun(simbol=91, frek=10,522)
        │       │   └── [1] Daun(simbol=103, frek=21,154)
        │       └── [1] Node(frek=42,747)
        │           ├── [0] Daun(simbol=97, frek=21,220)
        │           └── [1] Node(frek=21,527)
        │               ├── [0] Daun(simbol=107, frek=10,759)
        │               └── [1] Node(frek=10,768)
        │                   ├── [0] Daun(simbol=112, frek=5,369)
        │                   └── [1] Daun(simbol=83, frek=5,399)
        └── [1] Node(frek=184,822)
            ├── [0] Node(frek=90,147)
            │   ├── [0] Node(frek=44,286)
            │   │   ├── [0] Node(frek=21,940)
            │   │   │   ├── [0] Node(frek=10,916)
            │   │   │   │   ├── [0] Node(frek=5,430)
            │   │   │   │   │   ├── [0] Node(frek=2,700)
            │   │   │   │   │   │   ├── [0] Daun(simbol=162, frek=1,330)
            │   │   │   │   │   │   └── [1] Node(frek=1,370)
            │   │   │   │   │   │       ├── [0] Daun(simbol=222, frek=678)
            │   │   │   │   │   │       └── [1] Daun(simbol=227, frek=692)
            │   │   │   │   │   └── [1] Daun(simbol=18, frek=2,730)
            │   │   │   │   └── [1] Daun(simbol=135, frek=5,486)
            │   │   │   └── [1] Node(frek=11,024)
            │   │   │       ├── [0] Daun(simbol=8, frek=5,490)
            │   │   │       └── [1] Node(frek=5,534)
            │   │   │           ├── [0] Daun(simbol=71, frek=2,753)
            │   │   │           └── [1] Daun(simbol=195, frek=2,781)
            │   │   └── [1] Node(frek=22,346)
            │   │       ├── [0] Node(frek=11,133)
            │   │       │   ├── [0] Daun(simbol=137, frek=5,549)
            │   │       │   └── [1] Daun(simbol=148, frek=5,584)
            │   │       └── [1] Node(frek=11,213)
            │   │           ├── [0] Node(frek=5,587)
            │   │           │   ├── [0] Daun(simbol=197, frek=2,781)
            │   │           │   └── [1] Daun(simbol=72, frek=2,806)
            │   │           └── [1] Daun(simbol=136, frek=5,626)
            │   └── [1] Node(frek=45,861)
            │       ├── [0] Daun(simbol=98, frek=22,900)
            │       └── [1] Node(frek=22,961)
            │           ├── [0] Daun(simbol=92, frek=11,479)
            │           └── [1] Node(frek=11,482)
            │               ├── [0] Node(frek=5,673)
            │               │   ├── [0] Daun(simbol=16, frek=2,828)
            │               │   └── [1] Node(frek=2,845)
            │               │       ├── [0] Daun(simbol=216, frek=1,381)
            │               │       └── [1] Daun(simbol=161, frek=1,464)
            │               └── [1] Daun(simbol=84, frek=5,809)
            └── [1] Node(frek=94,675)
                ├── [0] Node(frek=46,851)
                │   ├── [0] Node(frek=23,395)
                │   │   ├── [0] Daun(simbol=3, frek=11,693)
                │   │   └── [1] Node(frek=11,702)
                │   │       ├── [0] Node(frek=5,837)
                │   │       │   ├── [0] Daun(simbol=17, frek=2,880)
                │   │       │   └── [1] Daun(simbol=15, frek=2,957)
                │   │       └── [1] Daun(simbol=147, frek=5,865)
                │   └── [1] Daun(simbol=102, frek=23,456)
                └── [1] Node(frek=47,824)
                    ├── [0] Node(frek=23,716)
                    │   ├── [0] Node(frek=11,817)
                    │   │   ├── [0] Daun(simbol=138, frek=5,904)
                    │   │   └── [1] Daun(simbol=139, frek=5,913)
                    │   └── [1] Node(frek=11,899)
                    │       ├── [0] Node(frek=5,940)
                    │       │   ├── [0] Node(frek=2,958)
                    │       │   │   ├── [0] Daun(simbol=185, frek=1,473)
                    │       │   │   └── [1] Daun(simbol=231, frek=1,485)
                    │       │   └── [1] Daun(simbol=73, frek=2,982)
                    │       └── [1] Daun(simbol=111, frek=5,959)
                    └── [1] Node(frek=24,108)
                        ├── [0] Node(frek=11,961)
                        │   ├── [0] Daun(simbol=146, frek=5,970)
                        │   └── [1] Daun(simbol=140, frek=5,991)
                        └── [1] Node(frek=12,147)
                            ├── [0] Daun(simbol=141, frek=6,029)
                            └── [1] Node(frek=6,118)
                                ├── [0] Daun(simbol=155, frek=3,043)
                                └── [1] Daun(simbol=196, frek=3,075)
```

</details>

### Tabel Kode Huffman

#### Kanal 0 (Red) (256 simbol unik)

15 simbol dengan frekuensi tertinggi:

| Simbol | Frekuensi | Panjang | Kode Huffman |
| :---: | ---: | :---: | :--- |
| 145 | 30,220 | 5 | `01101` |
| 146 | 29,386 | 5 | `01011` |
| 147 | 28,676 | 5 | `01001` |
| 148 | 27,533 | 5 | `00101` |
| 144 | 27,498 | 5 | `00100` |
| 149 | 24,513 | 6 | `111111` |
| 143 | 24,350 | 6 | `111110` |
| 142 | 21,333 | 6 | `110111` |
| 150 | 20,774 | 6 | `110011` |
| 141 | 18,886 | 6 | `101100` |
| 151 | 18,421 | 6 | `101001` |
| 140 | 16,502 | 6 | `100001` |
| 152 | 16,354 | 6 | `100000` |
| 139 | 14,626 | 6 | `010101` |
| 1 | 14,203 | 6 | `010001` |

<details>
<summary>Tabel Kode Lengkap Kanal 0 (Red) (256 simbol)</summary>

| Simbol | Frekuensi | Panjang | Kode Huffman |
| :---: | ---: | :---: | :--- |
| 145 | 30,220 | 5 | `01101` |
| 146 | 29,386 | 5 | `01011` |
| 147 | 28,676 | 5 | `01001` |
| 148 | 27,533 | 5 | `00101` |
| 144 | 27,498 | 5 | `00100` |
| 149 | 24,513 | 6 | `111111` |
| 143 | 24,350 | 6 | `111110` |
| 142 | 21,333 | 6 | `110111` |
| 150 | 20,774 | 6 | `110011` |
| 141 | 18,886 | 6 | `101100` |
| 151 | 18,421 | 6 | `101001` |
| 140 | 16,502 | 6 | `100001` |
| 152 | 16,354 | 6 | `100000` |
| 139 | 14,626 | 6 | `010101` |
| 1 | 14,203 | 6 | `010001` |
| 0 | 14,145 | 6 | `010000` |
| 153 | 13,812 | 6 | `001100` |
| 138 | 12,929 | 6 | `000011` |
| 154 | 12,380 | 6 | `000000` |
| 137 | 11,659 | 7 | `1110111` |
| 2 | 11,518 | 7 | `1110101` |
| 155 | 11,206 | 7 | `1110011` |
| 156 | 10,552 | 7 | `1101011` |
| 136 | 10,443 | 7 | `1101001` |
| 3 | 10,280 | 7 | `1100101` |
| 157 | 10,048 | 7 | `1100011` |
| 158 | 9,612 | 7 | `1011111` |
| 135 | 9,545 | 7 | `1011110` |
| 160 | 9,543 | 7 | `1011101` |
| 159 | 9,482 | 7 | `1011011` |
| 162 | 9,286 | 7 | `1010110` |
| 161 | 9,268 | 7 | `1010101` |
| 163 | 9,204 | 7 | `1010100` |
| 164 | 9,107 | 7 | `1010000` |
| 4 | 9,027 | 7 | `1001111` |
| 165 | 8,979 | 7 | `1001110` |
| 166 | 8,632 | 7 | `1001010` |
| 167 | 8,583 | 7 | `1001001` |
| 134 | 8,488 | 7 | `1001000` |
| 241 | 8,327 | 7 | `1000110` |
| 168 | 8,236 | 7 | `1000100` |
| 133 | 7,902 | 7 | `0111101` |
| 242 | 7,821 | 7 | `0111011` |
| 169 | 7,797 | 7 | `0111010` |
| 5 | 7,562 | 7 | `0110011` |
| 170 | 7,413 | 7 | `0110001` |
| 171 | 7,054 | 7 | `0011110` |
| 6 | 7,049 | 7 | `0011101` |
| 132 | 6,994 | 7 | `0011100` |
| 172 | 6,883 | 7 | `0011010` |
| 240 | 6,842 | 7 | `0001110` |
| 239 | 6,792 | 7 | `0001101` |
| 173 | 6,507 | 7 | `0001001` |
| 174 | 6,472 | 7 | `0001000` |
| 131 | 6,443 | 7 | `0000101` |
| 7 | 6,400 | 7 | `0000011` |
| 175 | 5,916 | 8 | `11110010` |
| 130 | 5,823 | 8 | `11101101` |
| 176 | 5,484 | 8 | `11100011` |
| 8 | 5,311 | 8 | `11011010` |
| 129 | 5,281 | 8 | `11011000` |
| 177 | 5,250 | 8 | `11010101` |
| 178 | 4,946 | 8 | `11000100` |
| 243 | 4,926 | 8 | `11000010` |
| 128 | 4,882 | 8 | `11000001` |
| 9 | 4,762 | 8 | `10111000` |
| 10 | 4,705 | 8 | `10110100` |
| 238 | 4,686 | 8 | `10101111` |
| 179 | 4,454 | 8 | `10011011` |
| 11 | 4,422 | 8 | `10011010` |
| 12 | 4,395 | 8 | `10011000` |
| 127 | 4,379 | 8 | `10010111` |
| 126 | 4,178 | 8 | `10001011` |
| 180 | 3,989 | 8 | `01111101` |
| 13 | 3,958 | 8 | `01111100` |
| 125 | 3,884 | 8 | `01110011` |
| 14 | 3,730 | 8 | `01100101` |
| 181 | 3,658 | 8 | `01100000` |
| 15 | 3,641 | 8 | `01010011` |
| 124 | 3,581 | 8 | `01010001` |
| 182 | 3,484 | 8 | `00110111` |
| 244 | 3,431 | 8 | `00011111` |
| 16 | 3,358 | 8 | `00011000` |
| 123 | 3,338 | 8 | `00010110` |
| 17 | 3,198 | 8 | `00001000` |
| 183 | 3,031 | 9 | `111101011` |
| 122 | 2,995 | 9 | `111101000` |
| 18 | 2,932 | 9 | `111100000` |
| 237 | 2,932 | 9 | `111100001` |
| 184 | 2,905 | 9 | `111011001` |
| 121 | 2,889 | 9 | `111010011` |
| 19 | 2,734 | 9 | `111000101` |
| 120 | 2,690 | 9 | `111000001` |
| 185 | 2,656 | 9 | `110110110` |
| 186 | 2,597 | 9 | `110100010` |
| 119 | 2,551 | 9 | `110010001` |
| 20 | 2,458 | 9 | `110000110` |
| 236 | 2,410 | 9 | `110000000` |
| 187 | 2,396 | 9 | `101110011` |
| 245 | 2,353 | 9 | `101101010` |
| 118 | 2,327 | 9 | `101011100` |
| 117 | 2,279 | 9 | `101000110` |
| 188 | 2,272 | 9 | `101000101` |
| 116 | 2,260 | 9 | `101000100` |
| 21 | 2,205 | 9 | `100110010` |
| 115 | 2,147 | 9 | `100101100` |
| 114 | 2,109 | 9 | `100011101` |
| 235 | 2,092 | 9 | `100011100` |
| 190 | 2,060 | 9 | `100010100` |
| 22 | 2,053 | 9 | `011111111` |
| 189 | 2,038 | 9 | `011111101` |
| 191 | 1,956 | 9 | `011110001` |
| 113 | 1,950 | 9 | `011110000` |
| 192 | 1,908 | 9 | `011100011` |
| 23 | 1,901 | 9 | `011100010` |
| 112 | 1,880 | 9 | `011100000` |
| 194 | 1,865 | 9 | `011001001` |
| 234 | 1,861 | 9 | `011001000` |
| 193 | 1,837 | 9 | `011000010` |
| 233 | 1,837 | 9 | `011000011` |
| 232 | 1,804 | 9 | `010100101` |
| 195 | 1,801 | 9 | `010100100` |
| 229 | 1,789 | 9 | `010100001` |
| 230 | 1,777 | 9 | `010100000` |
| 196 | 1,770 | 9 | `001111111` |
| 24 | 1,767 | 9 | `001111110` |
| 246 | 1,765 | 9 | `001111100` |
| 231 | 1,758 | 9 | `001101101` |
| 109 | 1,721 | 9 | `001101100` |
| 197 | 1,712 | 9 | `000111101` |
| 25 | 1,699 | 9 | `000111100` |
| 110 | 1,696 | 9 | `000110011` |
| 111 | 1,684 | 9 | `000101111` |
| 198 | 1,684 | 9 | `000110010` |
| 26 | 1,664 | 9 | `000101011` |
| 66 | 1,664 | 9 | `000101110` |
| 228 | 1,654 | 9 | `000101010` |
| 108 | 1,626 | 9 | `000101001` |
| 226 | 1,615 | 9 | `000101000` |
| 27 | 1,612 | 9 | `000010011` |
| 199 | 1,592 | 9 | `000010010` |
| 28 | 1,589 | 9 | `000001011` |
| 32 | 1,584 | 9 | `000001010` |
| 227 | 1,579 | 9 | `000001001` |
| 29 | 1,562 | 9 | `000001000` |
| 255 | 1,558 | 10 | `1111011111` |
| 202 | 1,547 | 10 | `1111011110` |
| 107 | 1,545 | 10 | `1111011101` |
| 31 | 1,539 | 10 | `1111011100` |
| 65 | 1,532 | 10 | `1111011011` |
| 67 | 1,523 | 10 | `1111011001` |
| 69 | 1,523 | 10 | `1111011010` |
| 225 | 1,519 | 10 | `1111011000` |
| 201 | 1,506 | 10 | `1111010101` |
| 63 | 1,504 | 10 | `1111010100` |
| 33 | 1,500 | 10 | `1111010011` |
| 68 | 1,498 | 10 | `1111010010` |
| 58 | 1,497 | 10 | `1111001110` |
| 64 | 1,497 | 10 | `1111001111` |
| 203 | 1,476 | 10 | `1111001101` |
| 30 | 1,474 | 10 | `1111001100` |
| 34 | 1,473 | 10 | `1111000101` |
| 56 | 1,473 | 10 | `1111000110` |
| 200 | 1,473 | 10 | `1111000111` |
| 60 | 1,468 | 10 | `1111000100` |
| 54 | 1,451 | 10 | `1110110001` |
| 205 | 1,450 | 10 | `1110110000` |
| 71 | 1,444 | 10 | `1110100101` |
| 224 | 1,430 | 10 | `1110100100` |
| 106 | 1,427 | 10 | `1110100011` |
| 62 | 1,425 | 10 | `1110100010` |
| 36 | 1,422 | 10 | `1110100001` |
| 35 | 1,418 | 10 | `1110100000` |
| 55 | 1,416 | 10 | `1110010111` |
| 206 | 1,412 | 10 | `1110010110` |
| 53 | 1,411 | 10 | `1110010101` |
| 57 | 1,404 | 10 | `1110010100` |
| 59 | 1,403 | 10 | `1110010011` |
| 204 | 1,377 | 10 | `1110010010` |
| 70 | 1,376 | 10 | `1110010001` |
| 72 | 1,373 | 10 | `1110010000` |
| 51 | 1,367 | 10 | `1110001001` |
| 45 | 1,366 | 10 | `1110001000` |
| 40 | 1,364 | 10 | `1110000111` |
| 61 | 1,363 | 10 | `1110000110` |
| 52 | 1,359 | 10 | `1110000101` |
| 223 | 1,341 | 10 | `1110000100` |
| 39 | 1,340 | 10 | `1110000001` |
| 207 | 1,338 | 10 | `1110000000` |
| 105 | 1,331 | 10 | `1101101111` |
| 43 | 1,327 | 10 | `1101101110` |
| 222 | 1,324 | 10 | `1101100111` |
| 73 | 1,323 | 10 | `1101100110` |
| 48 | 1,322 | 10 | `1101100101` |
| 212 | 1,321 | 10 | `1101100100` |
| 41 | 1,314 | 10 | `1101010011` |
| 50 | 1,310 | 10 | `1101010010` |
| 47 | 1,304 | 10 | `1101010001` |
| 76 | 1,302 | 10 | `1101010000` |
| 37 | 1,301 | 10 | `1101000111` |
| 208 | 1,297 | 10 | `1101000110` |
| 221 | 1,296 | 10 | `1101000011` |
| 42 | 1,287 | 10 | `1101000001` |
| 104 | 1,287 | 10 | `1101000010` |
| 217 | 1,285 | 10 | `1101000000` |
| 44 | 1,284 | 10 | `1100100111` |
| 38 | 1,281 | 10 | `1100100110` |
| 210 | 1,280 | 10 | `1100100101` |
| 74 | 1,271 | 10 | `1100100001` |
| 211 | 1,271 | 10 | `1100100100` |
| 49 | 1,262 | 10 | `1100100000` |
| 220 | 1,255 | 10 | `1100010111` |
| 46 | 1,253 | 10 | `1100010101` |
| 213 | 1,253 | 10 | `1100010110` |
| 77 | 1,238 | 10 | `1100001111` |
| 247 | 1,238 | 10 | `1100010100` |
| 218 | 1,232 | 10 | `1100001110` |
| 219 | 1,219 | 10 | `1100000011` |
| 209 | 1,217 | 10 | `1100000010` |
| 78 | 1,195 | 10 | `1011100101` |
| 79 | 1,189 | 10 | `1011100100` |
| 214 | 1,182 | 10 | `1011010110` |
| 75 | 1,175 | 10 | `1010111011` |
| 216 | 1,174 | 10 | `1010111010` |
| 215 | 1,160 | 10 | `1010001111` |
| 103 | 1,154 | 10 | `1010001110` |
| 82 | 1,107 | 10 | `1001100111` |
| 81 | 1,099 | 10 | `1001100110` |
| 80 | 1,096 | 10 | `1001011011` |
| 99 | 1,084 | 10 | `1001011010` |
| 248 | 1,067 | 10 | `1000111111` |
| 102 | 1,065 | 10 | `1000111110` |
| 83 | 1,063 | 10 | `1000111101` |
| 100 | 1,051 | 10 | `1000111100` |
| 101 | 1,048 | 10 | `1000101011` |
| 91 | 1,032 | 10 | `1000101010` |
| 87 | 1,025 | 10 | `0111111101` |
| 84 | 1,021 | 10 | `0111111100` |
| 97 | 1,016 | 10 | `0111111001` |
| 86 | 1,001 | 10 | `0111111000` |
| 98 | 995 | 10 | `0111100111` |
| 92 | 992 | 10 | `0111100110` |
| 93 | 989 | 10 | `0111100101` |
| 90 | 978 | 10 | `0111100100` |
| 89 | 973 | 10 | `0111001011` |
| 94 | 969 | 10 | `0111001010` |
| 95 | 965 | 10 | `0111001001` |
| 85 | 964 | 10 | `0111001000` |
| 88 | 955 | 10 | `0111000011` |
| 96 | 938 | 10 | `0111000010` |
| 249 | 834 | 10 | `0011111010` |
| 250 | 609 | 11 | `10110101111` |
| 251 | 510 | 11 | `00111110111` |
| 252 | 421 | 11 | `00111110110` |
| 253 | 314 | 12 | `101101011101` |
| 254 | 262 | 12 | `101101011100` |

</details>

#### Kanal 1 (Green) (256 simbol unik)

15 simbol dengan frekuensi tertinggi:

| Simbol | Frekuensi | Panjang | Kode Huffman |
| :---: | ---: | :---: | :--- |
| 123 | 28,968 | 5 | `01001` |
| 124 | 28,316 | 5 | `00111` |
| 125 | 26,466 | 5 | `00011` |
| 122 | 26,351 | 5 | `00001` |
| 126 | 24,088 | 6 | `111011` |
| 0 | 23,539 | 6 | `111010` |
| 121 | 22,922 | 6 | `111000` |
| 127 | 20,512 | 6 | `110100` |
| 120 | 19,823 | 6 | `110001` |
| 1 | 18,396 | 6 | `101110` |
| 119 | 17,473 | 6 | `101011` |
| 128 | 15,952 | 6 | `011110` |
| 2 | 15,546 | 6 | `011100` |
| 118 | 15,155 | 6 | `011010` |
| 117 | 13,062 | 6 | `000001` |

<details>
<summary>Tabel Kode Lengkap Kanal 1 (Green) (256 simbol)</summary>

| Simbol | Frekuensi | Panjang | Kode Huffman |
| :---: | ---: | :---: | :--- |
| 123 | 28,968 | 5 | `01001` |
| 124 | 28,316 | 5 | `00111` |
| 125 | 26,466 | 5 | `00011` |
| 122 | 26,351 | 5 | `00001` |
| 126 | 24,088 | 6 | `111011` |
| 0 | 23,539 | 6 | `111010` |
| 121 | 22,922 | 6 | `111000` |
| 127 | 20,512 | 6 | `110100` |
| 120 | 19,823 | 6 | `110001` |
| 1 | 18,396 | 6 | `101110` |
| 119 | 17,473 | 6 | `101011` |
| 128 | 15,952 | 6 | `011110` |
| 2 | 15,546 | 6 | `011100` |
| 118 | 15,155 | 6 | `011010` |
| 117 | 13,062 | 6 | `000001` |
| 3 | 12,603 | 7 | `1111100` |
| 129 | 12,476 | 7 | `1111010` |
| 116 | 11,304 | 7 | `1101110` |
| 130 | 10,164 | 7 | `1100111` |
| 4 | 10,087 | 7 | `1100110` |
| 115 | 10,058 | 7 | `1100101` |
| 114 | 8,838 | 7 | `1011001` |
| 153 | 8,708 | 7 | `1010101` |
| 150 | 8,702 | 7 | `1010100` |
| 131 | 8,688 | 7 | `1010011` |
| 151 | 8,678 | 7 | `1010010` |
| 148 | 8,660 | 7 | `1010000` |
| 152 | 8,635 | 7 | `1001111` |
| 154 | 8,525 | 7 | `1001110` |
| 155 | 8,518 | 7 | `1001101` |
| 5 | 8,509 | 7 | `1001100` |
| 149 | 8,507 | 7 | `1001010` |
| 156 | 8,452 | 7 | `1001001` |
| 157 | 8,357 | 7 | `1001000` |
| 113 | 8,345 | 7 | `1000110` |
| 147 | 8,230 | 7 | `1000101` |
| 159 | 8,211 | 7 | `1000011` |
| 158 | 8,208 | 7 | `1000010` |
| 240 | 8,027 | 7 | `0111111` |
| 146 | 7,929 | 7 | `0111110` |
| 160 | 7,871 | 7 | `0111010` |
| 145 | 7,709 | 7 | `0110110` |
| 161 | 7,596 | 7 | `0110011` |
| 112 | 7,547 | 7 | `0110010` |
| 132 | 7,546 | 7 | `0110001` |
| 6 | 7,463 | 7 | `0110000` |
| 144 | 7,370 | 7 | `0101101` |
| 143 | 7,294 | 7 | `0101010` |
| 133 | 7,160 | 7 | `0100011` |
| 162 | 7,118 | 7 | `0100010` |
| 142 | 7,069 | 7 | `0100000` |
| 141 | 6,840 | 7 | `0010111` |
| 134 | 6,821 | 7 | `0010101` |
| 163 | 6,776 | 7 | `0010100` |
| 140 | 6,775 | 7 | `0010011` |
| 241 | 6,756 | 7 | `0010010` |
| 111 | 6,734 | 7 | `0010001` |
| 7 | 6,606 | 7 | `0001010` |
| 138 | 6,595 | 7 | `0001001` |
| 239 | 6,547 | 7 | `0000001` |
| 139 | 6,513 | 7 | `0000000` |
| 135 | 6,399 | 8 | `11111101` |
| 137 | 6,392 | 8 | `11111100` |
| 164 | 6,354 | 8 | `11111011` |
| 136 | 6,317 | 8 | `11110111` |
| 110 | 6,202 | 8 | `11110011` |
| 238 | 5,990 | 8 | `11110001` |
| 165 | 5,891 | 8 | `11100111` |
| 166 | 5,883 | 8 | `11100110` |
| 8 | 5,823 | 8 | `11100101` |
| 109 | 5,672 | 8 | `11011110` |
| 9 | 5,425 | 8 | `11011010` |
| 108 | 5,279 | 8 | `11010110` |
| 167 | 5,225 | 8 | `11010101` |
| 107 | 4,919 | 8 | `11000011` |
| 10 | 4,872 | 8 | `11000001` |
| 168 | 4,853 | 8 | `10111111` |
| 11 | 4,462 | 8 | `10110101` |
| 106 | 4,378 | 8 | `10110000` |
| 198 | 4,302 | 8 | `10010111` |
| 169 | 4,206 | 8 | `10010110` |
| 199 | 4,107 | 8 | `10001000` |
| 12 | 4,048 | 8 | `10000010` |
| 105 | 4,042 | 8 | `10000001` |
| 242 | 3,954 | 8 | `01110111` |
| 170 | 3,729 | 8 | `01011111` |
| 13 | 3,709 | 8 | `01011101` |
| 104 | 3,693 | 8 | `01011100` |
| 237 | 3,658 | 8 | `01010111` |
| 200 | 3,647 | 8 | `01010110` |
| 197 | 3,618 | 8 | `01010010` |
| 171 | 3,471 | 8 | `00110100` |
| 103 | 3,430 | 8 | `00110000` |
| 14 | 3,231 | 9 | `111111101` |
| 102 | 3,230 | 9 | `111111100` |
| 15 | 3,179 | 9 | `111110101` |
| 172 | 3,136 | 9 | `111101101` |
| 16 | 3,017 | 9 | `111100001` |
| 101 | 2,879 | 9 | `111001001` |
| 196 | 2,839 | 9 | `110111110` |
| 173 | 2,780 | 9 | `110110110` |
| 17 | 2,701 | 9 | `110110010` |
| 100 | 2,642 | 9 | `110101110` |
| 18 | 2,505 | 9 | `110010011` |
| 99 | 2,480 | 9 | `110010001` |
| 174 | 2,477 | 9 | `110010000` |
| 201 | 2,441 | 9 | `110000100` |
| 195 | 2,438 | 9 | `110000001` |
| 186 | 2,401 | 9 | `101111101` |
| 98 | 2,350 | 9 | `101111011` |
| 185 | 2,308 | 9 | `101101111` |
| 19 | 2,306 | 9 | `101101110` |
| 184 | 2,255 | 9 | `101101100` |
| 183 | 2,222 | 9 | `101101000` |
| 175 | 2,188 | 9 | `101100010` |
| 243 | 2,179 | 9 | `101000110` |
| 202 | 2,161 | 9 | `101000101` |
| 20 | 2,154 | 9 | `101000100` |
| 187 | 2,107 | 9 | `100011111` |
| 21 | 2,086 | 9 | `100011110` |
| 97 | 2,079 | 9 | `100011101` |
| 194 | 2,066 | 9 | `100010011` |
| 182 | 2,055 | 9 | `100010010` |
| 96 | 2,050 | 9 | `100000111` |
| 188 | 2,039 | 9 | `100000110` |
| 22 | 2,007 | 9 | `100000001` |
| 193 | 1,998 | 9 | `100000000` |
| 95 | 1,970 | 9 | `011101101` |
| 176 | 1,969 | 9 | `011101100` |
| 203 | 1,968 | 9 | `011011111` |
| 236 | 1,955 | 9 | `011011101` |
| 23 | 1,918 | 9 | `011011100` |
| 31 | 1,873 | 9 | `010111101` |
| 181 | 1,852 | 9 | `010111100` |
| 192 | 1,850 | 9 | `010110011` |
| 189 | 1,840 | 9 | `010110010` |
| 94 | 1,833 | 9 | `010110001` |
| 24 | 1,825 | 9 | `010110000` |
| 177 | 1,821 | 9 | `010100111` |
| 29 | 1,809 | 9 | `010100011` |
| 44 | 1,806 | 9 | `010100010` |
| 34 | 1,795 | 9 | `010100001` |
| 25 | 1,780 | 9 | `010100000` |
| 27 | 1,779 | 9 | `010000111` |
| 178 | 1,777 | 9 | `010000110` |
| 191 | 1,775 | 9 | `010000101` |
| 42 | 1,769 | 9 | `010000100` |
| 32 | 1,767 | 9 | `001101111` |
| 93 | 1,766 | 9 | `001101110` |
| 30 | 1,762 | 9 | `001101101` |
| 190 | 1,751 | 9 | `001101100` |
| 43 | 1,747 | 9 | `001101011` |
| 28 | 1,732 | 9 | `001101010` |
| 36 | 1,728 | 9 | `001100101` |
| 41 | 1,728 | 9 | `001100110` |
| 204 | 1,728 | 9 | `001100111` |
| 33 | 1,722 | 9 | `001100100` |
| 26 | 1,718 | 9 | `001100010` |
| 180 | 1,716 | 9 | `001011011` |
| 54 | 1,712 | 9 | `001011010` |
| 40 | 1,700 | 9 | `001011001` |
| 39 | 1,698 | 9 | `001011000` |
| 37 | 1,695 | 9 | `001000011` |
| 205 | 1,686 | 9 | `001000010` |
| 92 | 1,670 | 9 | `001000000` |
| 179 | 1,670 | 9 | `001000001` |
| 35 | 1,660 | 9 | `000101110` |
| 47 | 1,660 | 9 | `000101111` |
| 91 | 1,657 | 9 | `000101101` |
| 51 | 1,656 | 9 | `000101100` |
| 48 | 1,655 | 9 | `000100011` |
| 52 | 1,651 | 9 | `000100010` |
| 45 | 1,647 | 9 | `000100001` |
| 38 | 1,639 | 9 | `000100000` |
| 53 | 1,633 | 10 | `1111111111` |
| 50 | 1,620 | 10 | `1111111110` |
| 207 | 1,619 | 10 | `1111111101` |
| 49 | 1,614 | 10 | `1111111100` |
| 46 | 1,592 | 10 | `1111101001` |
| 206 | 1,575 | 10 | `1111101000` |
| 55 | 1,533 | 10 | `1111011000` |
| 89 | 1,532 | 10 | `1111001011` |
| 56 | 1,518 | 10 | `1111001001` |
| 90 | 1,517 | 10 | `1111001000` |
| 208 | 1,504 | 10 | `1111000001` |
| 88 | 1,438 | 10 | `1111000000` |
| 57 | 1,437 | 10 | `1110010000` |
| 209 | 1,433 | 10 | `1101111111` |
| 61 | 1,414 | 10 | `1101111110` |
| 58 | 1,406 | 10 | `1101101111` |
| 59 | 1,399 | 10 | `1101101110` |
| 60 | 1,358 | 10 | `1101100111` |
| 87 | 1,355 | 10 | `1101100110` |
| 63 | 1,352 | 10 | `1101100011` |
| 210 | 1,343 | 10 | `1101100010` |
| 86 | 1,332 | 10 | `1101100001` |
| 244 | 1,329 | 10 | `1101100000` |
| 62 | 1,319 | 10 | `1101011110` |
| 64 | 1,308 | 10 | `1101010011` |
| 235 | 1,267 | 10 | `1101010010` |
| 82 | 1,261 | 10 | `1101010001` |
| 85 | 1,253 | 10 | `1101010000` |
| 81 | 1,244 | 10 | `1100100101` |
| 84 | 1,242 | 10 | `1100100100` |
| 67 | 1,221 | 10 | `1100001010` |
| 65 | 1,215 | 10 | `1100000001` |
| 83 | 1,211 | 10 | `1100000000` |
| 66 | 1,206 | 10 | `1011111001` |
| 80 | 1,180 | 10 | `1011111000` |
| 78 | 1,175 | 10 | `1011110101` |
| 211 | 1,173 | 10 | `1011110100` |
| 79 | 1,166 | 10 | `1011110011` |
| 69 | 1,165 | 10 | `1011110001` |
| 75 | 1,165 | 10 | `1011110010` |
| 73 | 1,145 | 10 | `1011110000` |
| 77 | 1,138 | 10 | `1011011011` |
| 68 | 1,136 | 10 | `1011011010` |
| 212 | 1,129 | 10 | `1011010011` |
| 72 | 1,110 | 10 | `1011010010` |
| 70 | 1,104 | 10 | `1011000111` |
| 76 | 1,101 | 10 | `1011000110` |
| 74 | 1,091 | 10 | `1010001111` |
| 71 | 1,058 | 10 | `1000111001` |
| 213 | 965 | 10 | `0110111100` |
| 234 | 912 | 10 | `0101001101` |
| 214 | 903 | 10 | `0101001100` |
| 215 | 839 | 10 | `0011000110` |
| 245 | 774 | 11 | `11110110010` |
| 216 | 763 | 11 | `11110010101` |
| 217 | 657 | 11 | `11010111110` |
| 233 | 636 | 11 | `11000010111` |
| 218 | 605 | 11 | `11000010110` |
| 219 | 557 | 11 | `10100011101` |
| 232 | 511 | 11 | `10001110001` |
| 221 | 508 | 11 | `10001110000` |
| 246 | 506 | 11 | `01101111011` |
| 220 | 488 | 11 | `01101111010` |
| 222 | 462 | 11 | `00110001111` |
| 231 | 420 | 11 | `00110001110` |
| 223 | 396 | 12 | `111101100111` |
| 224 | 384 | 12 | `111100101001` |
| 225 | 373 | 12 | `111100101000` |
| 230 | 370 | 12 | `111001000111` |
| 226 | 359 | 12 | `111001000110` |
| 247 | 356 | 12 | `111001000101` |
| 229 | 352 | 12 | `111001000100` |
| 228 | 336 | 12 | `110101111111` |
| 227 | 331 | 12 | `110101111110` |
| 248 | 271 | 12 | `101000111001` |
| 249 | 189 | 13 | `1111011001100` |
| 250 | 109 | 14 | `11110110011011` |
| 251 | 95 | 14 | `11110110011010` |
| 252 | 82 | 14 | `10100011100011` |
| 253 | 62 | 14 | `10100011100010` |
| 255 | 61 | 14 | `10100011100001` |
| 254 | 57 | 14 | `10100011100000` |

</details>

#### Kanal 2 (Blue) (256 simbol unik)

15 simbol dengan frekuensi tertinggi:

| Simbol | Frekuensi | Panjang | Kode Huffman |
| :---: | ---: | :---: | :--- |
| 0 | 35,273 | 5 | `10010` |
| 100 | 25,813 | 5 | `00100` |
| 99 | 25,580 | 5 | `00011` |
| 101 | 24,466 | 5 | `00000` |
| 102 | 23,456 | 6 | `111101` |
| 98 | 22,900 | 6 | `111010` |
| 97 | 21,220 | 6 | `110110` |
| 103 | 21,154 | 6 | `110101` |
| 96 | 18,916 | 6 | `101101` |
| 104 | 17,972 | 6 | `100111` |
| 95 | 17,008 | 6 | `011111` |
| 105 | 15,201 | 6 | `010111` |
| 94 | 14,922 | 6 | `010101` |
| 1 | 14,367 | 6 | `010010` |
| 2 | 13,457 | 6 | `001110` |

<details>
<summary>Tabel Kode Lengkap Kanal 2 (Blue) (256 simbol)</summary>

| Simbol | Frekuensi | Panjang | Kode Huffman |
| :---: | ---: | :---: | :--- |
| 0 | 35,273 | 5 | `10010` |
| 100 | 25,813 | 5 | `00100` |
| 99 | 25,580 | 5 | `00011` |
| 101 | 24,466 | 5 | `00000` |
| 102 | 23,456 | 6 | `111101` |
| 98 | 22,900 | 6 | `111010` |
| 97 | 21,220 | 6 | `110110` |
| 103 | 21,154 | 6 | `110101` |
| 96 | 18,916 | 6 | `101101` |
| 104 | 17,972 | 6 | `100111` |
| 95 | 17,008 | 6 | `011111` |
| 105 | 15,201 | 6 | `010111` |
| 94 | 14,922 | 6 | `010101` |
| 1 | 14,367 | 6 | `010010` |
| 2 | 13,457 | 6 | `001110` |
| 93 | 12,997 | 6 | `001011` |
| 106 | 12,755 | 6 | `000101` |
| 3 | 11,693 | 7 | `1111000` |
| 92 | 11,479 | 7 | `1110110` |
| 107 | 10,759 | 7 | `1101110` |
| 91 | 10,522 | 7 | `1101001` |
| 4 | 9,428 | 7 | `1011000` |
| 90 | 9,124 | 7 | `1010001` |
| 108 | 8,703 | 7 | `1000100` |
| 89 | 8,664 | 7 | `1000011` |
| 5 | 8,107 | 7 | `0111001` |
| 88 | 7,966 | 7 | `0110101` |
| 238 | 7,765 | 7 | `0110010` |
| 109 | 7,488 | 7 | `0101101` |
| 87 | 7,336 | 7 | `0101000` |
| 6 | 7,027 | 7 | `0100010` |
| 86 | 6,784 | 7 | `0100000` |
| 239 | 6,736 | 7 | `0011111` |
| 236 | 6,664 | 7 | `0011011` |
| 110 | 6,540 | 7 | `0011001` |
| 237 | 6,506 | 7 | `0011000` |
| 7 | 6,374 | 7 | `0010100` |
| 85 | 6,354 | 7 | `0001001` |
| 143 | 6,238 | 7 | `0001000` |
| 145 | 6,214 | 7 | `0000110` |
| 142 | 6,182 | 7 | `0000101` |
| 144 | 6,156 | 7 | `0000100` |
| 141 | 6,029 | 8 | `11111110` |
| 140 | 5,991 | 8 | `11111101` |
| 146 | 5,970 | 8 | `11111100` |
| 111 | 5,959 | 8 | `11111011` |
| 139 | 5,913 | 8 | `11111001` |
| 138 | 5,904 | 8 | `11111000` |
| 147 | 5,865 | 8 | `11110011` |
| 84 | 5,809 | 8 | `11101111` |
| 136 | 5,626 | 8 | `11100111` |
| 148 | 5,584 | 8 | `11100101` |
| 137 | 5,549 | 8 | `11100100` |
| 8 | 5,490 | 8 | `11100010` |
| 135 | 5,486 | 8 | `11100001` |
| 83 | 5,399 | 8 | `11011111` |
| 112 | 5,369 | 8 | `11011110` |
| 134 | 5,221 | 8 | `11001111` |
| 149 | 5,205 | 8 | `11001110` |
| 235 | 5,198 | 8 | `11001101` |
| 133 | 5,186 | 8 | `11001100` |
| 132 | 5,141 | 8 | `11001010` |
| 113 | 5,103 | 8 | `11001000` |
| 131 | 5,063 | 8 | `11000111` |
| 130 | 4,981 | 8 | `11000101` |
| 150 | 4,957 | 8 | `11000011` |
| 82 | 4,932 | 8 | `11000010` |
| 125 | 4,839 | 8 | `11000000` |
| 128 | 4,816 | 8 | `10111111` |
| 114 | 4,795 | 8 | `10111110` |
| 129 | 4,780 | 8 | `10111100` |
| 81 | 4,764 | 8 | `10111011` |
| 234 | 4,728 | 8 | `10111001` |
| 9 | 4,719 | 8 | `10111000` |
| 123 | 4,718 | 8 | `10110011` |
| 127 | 4,715 | 8 | `10110010` |
| 116 | 4,712 | 8 | `10101111` |
| 122 | 4,695 | 8 | `10101101` |
| 115 | 4,685 | 8 | `10101100` |
| 120 | 4,674 | 8 | `10101011` |
| 121 | 4,660 | 8 | `10101010` |
| 240 | 4,628 | 8 | `10101000` |
| 124 | 4,627 | 8 | `10100111` |
| 126 | 4,605 | 8 | `10100110` |
| 117 | 4,488 | 8 | `10011011` |
| 119 | 4,461 | 8 | `10011001` |
| 151 | 4,456 | 8 | `10011000` |
| 118 | 4,437 | 8 | `10001110` |
| 80 | 4,381 | 8 | `10001100` |
| 10 | 4,247 | 8 | `10000001` |
| 79 | 4,195 | 8 | `01111010` |
| 152 | 4,035 | 8 | `01101111` |
| 78 | 3,850 | 8 | `01100011` |
| 11 | 3,789 | 8 | `01100000` |
| 153 | 3,676 | 8 | `01010011` |
| 77 | 3,656 | 8 | `01001111` |
| 233 | 3,650 | 8 | `01001110` |
| 76 | 3,552 | 8 | `01000110` |
| 12 | 3,529 | 8 | `01000011` |
| 154 | 3,401 | 8 | `00111101` |
| 13 | 3,329 | 8 | `00111100` |
| 75 | 3,302 | 8 | `00110101` |
| 241 | 3,275 | 8 | `00101011` |
| 14 | 3,197 | 8 | `00101010` |
| 74 | 3,136 | 8 | `00001111` |
| 196 | 3,075 | 9 | `111111111` |
| 155 | 3,043 | 9 | `111111110` |
| 73 | 2,982 | 9 | `111110101` |
| 15 | 2,957 | 9 | `111100101` |
| 17 | 2,880 | 9 | `111100100` |
| 16 | 2,828 | 9 | `111011100` |
| 72 | 2,806 | 9 | `111001101` |
| 195 | 2,781 | 9 | `111000111` |
| 197 | 2,781 | 9 | `111001100` |
| 71 | 2,753 | 9 | `111000110` |
| 18 | 2,730 | 9 | `111000001` |
| 156 | 2,655 | 9 | `110100011` |
| 194 | 2,626 | 9 | `110100010` |
| 66 | 2,621 | 9 | `110100001` |
| 193 | 2,608 | 9 | `110100000` |
| 70 | 2,570 | 9 | `110010110` |
| 198 | 2,539 | 9 | `110010010` |
| 69 | 2,508 | 9 | `110001101` |
| 19 | 2,498 | 9 | `110001100` |
| 68 | 2,485 | 9 | `110001001` |
| 64 | 2,476 | 9 | `110001000` |
| 67 | 2,468 | 9 | `110000011` |
| 157 | 2,444 | 9 | `110000010` |
| 65 | 2,378 | 9 | `101111010` |
| 63 | 2,360 | 9 | `101110100` |
| 192 | 2,354 | 9 | `101011101` |
| 20 | 2,347 | 9 | `101011100` |
| 62 | 2,322 | 9 | `101010011` |
| 21 | 2,305 | 9 | `101001011` |
| 61 | 2,290 | 9 | `101001010` |
| 191 | 2,274 | 9 | `101001001` |
| 58 | 2,273 | 9 | `101001000` |
| 37 | 2,251 | 9 | `101000010` |
| 60 | 2,244 | 9 | `101000000` |
| 56 | 2,236 | 9 | `100110101` |
| 57 | 2,231 | 9 | `100110100` |
| 46 | 2,228 | 9 | `100011111` |
| 39 | 2,210 | 9 | `100011010` |
| 41 | 2,210 | 9 | `100011011` |
| 22 | 2,183 | 9 | `100010110` |
| 54 | 2,183 | 9 | `100010111` |
| 199 | 2,180 | 9 | `100010101` |
| 40 | 2,176 | 9 | `100001011` |
| 232 | 2,176 | 9 | `100010100` |
| 43 | 2,139 | 9 | `100001000` |
| 45 | 2,137 | 9 | `100000111` |
| 55 | 2,136 | 9 | `100000110` |
| 200 | 2,134 | 9 | `100000101` |
| 38 | 2,126 | 9 | `100000100` |
| 42 | 2,125 | 9 | `100000001` |
| 44 | 2,116 | 9 | `100000000` |
| 51 | 2,109 | 9 | `011110111` |
| 36 | 2,101 | 9 | `011110110` |
| 59 | 2,097 | 9 | `011110011` |
| 203 | 2,094 | 9 | `011110010` |
| 189 | 2,093 | 9 | `011110001` |
| 190 | 2,082 | 9 | `011110000` |
| 24 | 2,080 | 9 | `011101111` |
| 23 | 2,079 | 9 | `011101101` |
| 202 | 2,079 | 9 | `011101110` |
| 52 | 2,053 | 9 | `011101010` |
| 242 | 2,053 | 9 | `011101011` |
| 158 | 2,052 | 9 | `011101001` |
| 47 | 2,041 | 9 | `011101000` |
| 208 | 2,024 | 9 | `011100010` |
| 35 | 2,022 | 9 | `011100001` |
| 207 | 2,017 | 9 | `011100000` |
| 53 | 2,013 | 9 | `011011101` |
| 201 | 2,003 | 9 | `011011100` |
| 204 | 2,000 | 9 | `011011011` |
| 31 | 1,990 | 9 | `011011010` |
| 50 | 1,989 | 9 | `011011001` |
| 34 | 1,988 | 9 | `011011000` |
| 49 | 1,973 | 9 | `011010011` |
| 33 | 1,968 | 9 | `011010010` |
| 48 | 1,967 | 9 | `011010001` |
| 32 | 1,956 | 9 | `011001111` |
| 188 | 1,954 | 9 | `011001110` |
| 205 | 1,946 | 9 | `011001101` |
| 206 | 1,944 | 9 | `011001100` |
| 25 | 1,902 | 9 | `011000100` |
| 209 | 1,901 | 9 | `011000011` |
| 213 | 1,896 | 9 | `011000010` |
| 30 | 1,879 | 9 | `010110010` |
| 212 | 1,852 | 9 | `010110001` |
| 29 | 1,843 | 9 | `010110000` |
| 27 | 1,839 | 9 | `010100101` |
| 28 | 1,828 | 9 | `010100100` |
| 26 | 1,826 | 9 | `010011011` |
| 187 | 1,798 | 9 | `010011001` |
| 210 | 1,789 | 9 | `010011000` |
| 215 | 1,788 | 9 | `010001111` |
| 214 | 1,771 | 9 | `010001110` |
| 211 | 1,740 | 9 | `010000101` |
| 159 | 1,723 | 9 | `010000100` |
| 186 | 1,688 | 9 | `001101001` |
| 160 | 1,589 | 9 | `000011101` |
| 231 | 1,485 | 10 | `1111101001` |
| 185 | 1,473 | 10 | `1111101000` |
| 161 | 1,464 | 10 | `1110111011` |
| 216 | 1,381 | 10 | `1110111010` |
| 162 | 1,330 | 10 | `1110000000` |
| 243 | 1,307 | 10 | `1100101111` |
| 217 | 1,290 | 10 | `1100100111` |
| 184 | 1,277 | 10 | `1100100110` |
| 183 | 1,192 | 10 | `1011110110` |
| 163 | 1,187 | 10 | `1011101011` |
| 165 | 1,161 | 10 | `1010100101` |
| 164 | 1,157 | 10 | `1010100100` |
| 170 | 1,132 | 10 | `1010000111` |
| 169 | 1,129 | 10 | `1010000110` |
| 168 | 1,126 | 10 | `1010000011` |
| 171 | 1,120 | 10 | `1010000010` |
| 167 | 1,109 | 10 | `1000111101` |
| 172 | 1,103 | 10 | `1000111100` |
| 230 | 1,086 | 10 | `1000010101` |
| 166 | 1,081 | 10 | `1000010100` |
| 182 | 1,079 | 10 | `1000010011` |
| 173 | 1,054 | 10 | `0111011001` |
| 174 | 1,023 | 10 | `0111011000` |
| 175 | 1,017 | 10 | `0111000111` |
| 176 | 1,014 | 10 | `0111000110` |
| 181 | 985 | 10 | `0110100001` |
| 178 | 975 | 10 | `0110100000` |
| 179 | 974 | 10 | `0110001011` |
| 177 | 960 | 10 | `0110001010` |
| 180 | 948 | 10 | `0101100111` |
| 229 | 943 | 10 | `0101100110` |
| 218 | 919 | 10 | `0100110101` |
| 219 | 880 | 10 | `0100110100` |
| 244 | 826 | 10 | `0011010001` |
| 220 | 761 | 10 | `0000111001` |
| 228 | 745 | 10 | `0000111000` |
| 227 | 692 | 11 | `11100000011` |
| 222 | 678 | 11 | `11100000010` |
| 221 | 662 | 11 | `11001011101` |
| 226 | 631 | 11 | `11001011100` |
| 223 | 609 | 11 | `10111101111` |
| 245 | 607 | 11 | `10111101110` |
| 225 | 597 | 11 | `10111010101` |
| 224 | 589 | 11 | `10111010100` |
| 246 | 491 | 11 | `10000100100` |
| 247 | 321 | 12 | `100001001011` |
| 248 | 237 | 12 | `001101000011` |
| 249 | 196 | 12 | `001101000010` |
| 255 | 161 | 12 | `001101000000` |
| 250 | 127 | 13 | `1000010010101` |
| 251 | 98 | 13 | `0011010000011` |
| 253 | 74 | 13 | `0011010000010` |
| 252 | 72 | 14 | `10000100101001` |
| 254 | 50 | 14 | `10000100101000` |

</details>

### Perbandingan `awal.bmp` dengan `hasil.bmp`: Huffman Lossless (Rasio 8.69%)

- **Status Histogram**: `IDENTIK (Citra Sama)`
- **File Gambar**: `output/perbandingan_huffman_tantangan.png`

![Perbandingan RGB Huffman Lossless](perbandingan_huffman_tantangan.png)

---

## 2. Opsi [2] — Konversi ke `Grayscale (L)` (`output/op_kompresi/huffman_gray/`)

### HASIL PEMAMPATAN: Huffman (Lossless) — Mode `L`

| Parameter | Nilai |
| :--- | :--- |
| Metode | Huffman (Lossless) |
| Mode Warna Masukan | `L` (1 kanal) |
| Ukuran Data Piksel Asli | 8,734,720 bit (1,091,840.00 byte) |
| Ukuran Bitstream Terkompresi | 7,965,349 bit (995,668.62 byte) |
| Rasio Kompresi (Bitstream) | 8.81% |
| RMS Error (`awal.bmp` vs `hasil.bmp`) | 0.0000 (0 piksel berbeda) |
| PSNR | tak hingga (Lossless Sempurna) |

### Pipeline File `.bmp → .bin → .bmp`

| Tahap | File | Ukuran di Disk | Keterangan |
| :--- | :--- | ---: | :--- |
| 1. Encode ke BMP Awal | `output/op_kompresi/huffman_gray/awal.bmp` | 1,096,758 byte | Citra mentah tak terkompresi |
| 2. Kompresi ke Biner | `output/op_kompresi/huffman_gray/terkompresi.bin` | 996,977 byte | Header `PCD1` (metode `1`), efisiensi **9.10%** |
| 3. Decode ke BMP Hasil | `output/op_kompresi/huffman_gray/hasil.bmp` | 1,096,758 byte | Hasil rekonstruksi identik dengan `awal.bmp` |

### Tree Biner Huffman

#### Grayscale (L)

Ringkasan 4 level teratas dari akar:

```text
Node(frek=1,091,840)
├── [0] Node(frek=453,943)
│   ├── [0] Node(frek=213,918)
│   │   ├── [0] Node(frek=103,916) ...
│   │   └── [1] Node(frek=110,002) ...
│   └── [1] Node(frek=240,025)
│       ├── [0] Node(frek=116,165) ...
│       └── [1] Node(frek=123,860) ...
└── [1] Node(frek=637,897)
    ├── [0] Node(frek=278,042)
    │   ├── [0] Node(frek=134,544) ...
    │   └── [1] Node(frek=143,498) ...
    └── [1] Node(frek=359,855)
        ├── [0] Node(frek=166,078) ...
        └── [1] Node(frek=193,777) ...
```

<details>
<summary>Tree Biner Lengkap Grayscale (L) (256 daun)</summary>

```text
Node(frek=1,091,840)
├── [0] Node(frek=453,943)
│   ├── [0] Node(frek=213,918)
│   │   ├── [0] Node(frek=103,916)
│   │   │   ├── [0] Node(frek=51,307)
│   │   │   │   ├── [0] Daun(simbol=125, frek=25,529)
│   │   │   │   └── [1] Node(frek=25,778)
│   │   │   │       ├── [0] Node(frek=12,867)
│   │   │   │       │   ├── [0] Node(frek=6,407)
│   │   │   │       │   │   ├── [0] Node(frek=3,195)
│   │   │   │       │   │   │   ├── [0] Daun(simbol=210, frek=1,597)
│   │   │   │       │   │   │   └── [1] Daun(simbol=46, frek=1,598)
│   │   │   │       │   │   └── [1] Node(frek=3,212)
│   │   │   │       │   │       ├── [0] Daun(simbol=209, frek=1,603)
│   │   │   │       │   │       └── [1] Daun(simbol=26, frek=1,609)
│   │   │   │       │   └── [1] Node(frek=6,460)
│   │   │   │       │       ├── [0] Daun(simbol=105, frek=3,228)
│   │   │   │       │       └── [1] Node(frek=3,232)
│   │   │   │       │           ├── [0] Daun(simbol=41, frek=1,616)
│   │   │   │       │           └── [1] Daun(simbol=42, frek=1,616)
│   │   │   │       └── [1] Daun(simbol=2, frek=12,911)
│   │   │   └── [1] Node(frek=52,609)
│   │   │       ├── [0] Node(frek=26,015)
│   │   │       │   ├── [0] Node(frek=12,975)
│   │   │       │   │   ├── [0] Daun(simbol=239, frek=6,483)
│   │   │       │   │   └── [1] Node(frek=6,492)
│   │   │       │   │       ├── [0] Node(frek=3,240)
│   │   │       │   │       │   ├── [0] Daun(simbol=40, frek=1,619)
│   │   │       │   │       │   └── [1] Daun(simbol=48, frek=1,621)
│   │   │       │   │       └── [1] Node(frek=3,252)
│   │   │       │   │           ├── [0] Daun(simbol=45, frek=1,622)
│   │   │       │   │           └── [1] Daun(simbol=201, frek=1,630)
│   │   │       │   └── [1] Node(frek=13,040)
│   │   │       │       ├── [0] Daun(simbol=7, frek=6,504)
│   │   │       │       └── [1] Node(frek=6,536)
│   │   │       │           ├── [0] Node(frek=3,266)
│   │   │       │           │   ├── [0] Daun(simbol=37, frek=1,632)
│   │   │       │           │   └── [1] Daun(simbol=25, frek=1,634)
│   │   │       │           └── [1] Node(frek=3,270)
│   │   │       │               ├── [0] Daun(simbol=36, frek=1,634)
│   │   │       │               └── [1] Daun(simbol=192, frek=1,636)
│   │   │       └── [1] Node(frek=26,594)
│   │   │           ├── [0] Node(frek=13,236)
│   │   │           │   ├── [0] Node(frek=6,599)
│   │   │           │   │   ├── [0] Node(frek=3,286)
│   │   │           │   │   │   ├── [0] Node(frek=1,640)
│   │   │           │   │   │   │   ├── [0] Node(frek=801)
│   │   │           │   │   │   │   │   ├── [0] Daun(simbol=228, frek=400)
│   │   │           │   │   │   │   │   └── [1] Daun(simbol=227, frek=401)
│   │   │           │   │   │   │   └── [1] Daun(simbol=219, frek=839)
│   │   │           │   │   │   └── [1] Daun(simbol=35, frek=1,646)
│   │   │           │   │   └── [1] Node(frek=3,313)
│   │   │           │   │       ├── [0] Daun(simbol=50, frek=1,656)
│   │   │           │   │       └── [1] Daun(simbol=49, frek=1,657)
│   │   │           │   └── [1] Daun(simbol=165, frek=6,637)
│   │   │           └── [1] Node(frek=13,358)
│   │   │               ├── [0] Node(frek=6,651)
│   │   │               │   ├── [0] Daun(simbol=172, frek=3,322)
│   │   │               │   └── [1] Node(frek=3,329)
│   │   │               │       ├── [0] Daun(simbol=80, frek=1,662)
│   │   │               │       └── [1] Daun(simbol=38, frek=1,667)
│   │   │               └── [1] Node(frek=6,707)
│   │   │                   ├── [0] Node(frek=3,350)
│   │   │                   │   ├── [0] Daun(simbol=24, frek=1,673)
│   │   │                   │   └── [1] Daun(simbol=89, frek=1,677)
│   │   │                   └── [1] Node(frek=3,357)
│   │   │                       ├── [0] Daun(simbol=44, frek=1,678)
│   │   │                       └── [1] Daun(simbol=92, frek=1,679)
│   │   └── [1] Node(frek=110,002)
│   │       ├── [0] Node(frek=54,014)
│   │       │   ├── [0] Daun(simbol=128, frek=26,884)
│   │       │   └── [1] Node(frek=27,130)
│   │       │       ├── [0] Node(frek=13,454)
│   │       │       │   ├── [0] Daun(simbol=114, frek=6,710)
│   │       │       │   └── [1] Node(frek=6,744)
│   │       │       │       ├── [0] Daun(simbol=13, frek=3,372)
│   │       │       │       └── [1] Node(frek=3,372)
│   │       │       │           ├── [0] Daun(simbol=207, frek=1,684)
│   │       │       │           └── [1] Daun(simbol=206, frek=1,688)
│   │       │       └── [1] Node(frek=13,676)
│   │       │           ├── [0] Node(frek=6,769)
│   │       │           │   ├── [0] Daun(simbol=106, frek=3,373)
│   │       │           │   └── [1] Daun(simbol=185, frek=3,396)
│   │       │           └── [1] Daun(simbol=164, frek=6,907)
│   │       └── [1] Node(frek=55,988)
│   │           ├── [0] Node(frek=27,633)
│   │           │   ├── [0] Daun(simbol=132, frek=13,693)
│   │           │   └── [1] Node(frek=13,940)
│   │           │       ├── [0] Node(frek=6,922)
│   │           │       │   ├── [0] Node(frek=3,452)
│   │           │       │   │   ├── [0] Daun(simbol=90, frek=1,723)
│   │           │       │   │   └── [1] Daun(simbol=81, frek=1,729)
│   │           │       │   └── [1] Node(frek=3,470)
│   │           │       │       ├── [0] Daun(simbol=22, frek=1,734)
│   │           │       │       └── [1] Daun(simbol=91, frek=1,736)
│   │           │       └── [1] Node(frek=7,018)
│   │           │           ├── [0] Node(frek=3,486)
│   │           │           │   ├── [0] Daun(simbol=88, frek=1,743)
│   │           │           │   └── [1] Daun(simbol=93, frek=1,743)
│   │           │           └── [1] Node(frek=3,532)
│   │           │               ├── [0] Daun(simbol=23, frek=1,749)
│   │           │               └── [1] Daun(simbol=87, frek=1,783)
│   │           └── [1] Daun(simbol=127, frek=28,355)
│   └── [1] Node(frek=240,025)
│       ├── [0] Node(frek=116,165)
│       │   ├── [0] Node(frek=57,275)
│       │   │   ├── [0] Daun(simbol=126, frek=28,633)
│       │   │   └── [1] Node(frek=28,642)
│       │   │       ├── [0] Node(frek=14,185)
│       │   │       │   ├── [0] Daun(simbol=139, frek=7,071)
│       │   │       │   └── [1] Daun(simbol=140, frek=7,114)
│       │   │       └── [1] Node(frek=14,457)
│       │   │           ├── [0] Daun(simbol=138, frek=7,208)
│       │   │           └── [1] Node(frek=7,249)
│       │   │               ├── [0] Node(frek=3,599)
│       │   │               │   ├── [0] Node(frek=1,783)
│       │   │               │   │   ├── [0] Node(frek=855)
│       │   │               │   │   │   ├── [0] Daun(simbol=230, frek=427)
│       │   │               │   │   │   └── [1] Daun(simbol=229, frek=428)
│       │   │               │   │   └── [1] Daun(simbol=218, frek=928)
│       │   │               │   └── [1] Daun(simbol=94, frek=1,816)
│       │   │               └── [1] Node(frek=3,650)
│       │   │                   ├── [0] Daun(simbol=82, frek=1,823)
│       │   │                   └── [1] Daun(simbol=86, frek=1,827)
│       │   └── [1] Node(frek=58,890)
│       │       ├── [0] Node(frek=29,309)
│       │       │   ├── [0] Node(frek=14,582)
│       │       │   │   ├── [0] Daun(simbol=141, frek=7,272)
│       │       │   │   └── [1] Node(frek=7,310)
│       │       │   │       ├── [0] Daun(simbol=171, frek=3,651)
│       │       │   │       └── [1] Daun(simbol=107, frek=3,659)
│       │       │   └── [1] Node(frek=14,727)
│       │       │       ├── [0] Daun(simbol=143, frek=7,358)
│       │       │       └── [1] Daun(simbol=6, frek=7,369)
│       │       └── [1] Node(frek=29,581)
│       │           ├── [0] Node(frek=14,782)
│       │           │   ├── [0] Daun(simbol=163, frek=7,376)
│       │           │   └── [1] Daun(simbol=137, frek=7,406)
│       │           └── [1] Daun(simbol=121, frek=14,799)
│       └── [1] Node(frek=123,860)
│           ├── [0] Node(frek=60,642)
│           │   ├── [0] Node(frek=29,777)
│           │   │   ├── [0] Node(frek=14,829)
│           │   │   │   ├── [0] Daun(simbol=142, frek=7,409)
│           │   │   │   └── [1] Node(frek=7,420)
│           │   │   │       ├── [0] Daun(simbol=242, frek=3,689)
│           │   │   │       └── [1] Node(frek=3,731)
│           │   │   │           ├── [0] Daun(simbol=95, frek=1,840)
│           │   │   │           └── [1] Node(frek=1,891)
│           │   │   │               ├── [0] Node(frek=928)
│           │   │   │               │   ├── [0] Daun(simbol=225, frek=458)
│           │   │   │               │   └── [1] Daun(simbol=226, frek=470)
│           │   │   │               └── [1] Node(frek=963)
│           │   │   │                   ├── [0] Daun(simbol=246, frek=474)
│           │   │   │                   └── [1] Daun(simbol=231, frek=489)
│           │   │   └── [1] Node(frek=14,948)
│           │   │       ├── [0] Daun(simbol=115, frek=7,424)
│           │   │       └── [1] Daun(simbol=162, frek=7,524)
│           │   └── [1] Node(frek=30,865)
│           │       ├── [0] Node(frek=15,353)
│           │       │   ├── [0] Node(frek=7,634)
│           │       │   │   ├── [0] Daun(simbol=189, frek=3,803)
│           │       │   │   └── [1] Node(frek=3,831)
│           │       │   │       ├── [0] Daun(simbol=96, frek=1,913)
│           │       │   │       └── [1] Daun(simbol=85, frek=1,918)
│           │       │   └── [1] Daun(simbol=145, frek=7,719)
│           │       └── [1] Node(frek=15,512)
│           │           ├── [0] Node(frek=7,750)
│           │           │   ├── [0] Node(frek=3,854)
│           │           │   │   ├── [0] Daun(simbol=84, frek=1,923)
│           │           │   │   └── [1] Daun(simbol=178, frek=1,931)
│           │           │   └── [1] Node(frek=3,896)
│           │           │       ├── [0] Daun(simbol=177, frek=1,940)
│           │           │       └── [1] Daun(simbol=20, frek=1,956)
│           │           └── [1] Daun(simbol=136, frek=7,762)
│           └── [1] Node(frek=63,218)
│               ├── [0] Node(frek=31,228)
│               │   ├── [0] Node(frek=15,554)
│               │   │   ├── [0] Daun(simbol=240, frek=7,771)
│               │   │   └── [1] Daun(simbol=161, frek=7,783)
│               │   └── [1] Node(frek=15,674)
│               │       ├── [0] Daun(simbol=144, frek=7,827)
│               │       └── [1] Node(frek=7,847)
│               │           ├── [0] Daun(simbol=170, frek=3,914)
│               │           └── [1] Node(frek=3,933)
│               │               ├── [0] Daun(simbol=191, frek=1,957)
│               │               └── [1] Daun(simbol=83, frek=1,976)
│               └── [1] Node(frek=31,990)
│                   ├── [0] Node(frek=15,861)
│                   │   ├── [0] Node(frek=7,888)
│                   │   │   ├── [0] Daun(simbol=12, frek=3,934)
│                   │   │   └── [1] Daun(simbol=108, frek=3,954)
│                   │   └── [1] Daun(simbol=146, frek=7,973)
│                   └── [1] Node(frek=16,129)
│                       ├── [0] Node(frek=8,036)
│                       │   ├── [0] Node(frek=3,969)
│                       │   │   ├── [0] Daun(simbol=97, frek=1,978)
│                       │   │   └── [1] Daun(simbol=21, frek=1,991)
│                       │   └── [1] Node(frek=4,067)
│                       │       ├── [0] Daun(simbol=179, frek=2,028)
│                       │       └── [1] Daun(simbol=243, frek=2,039)
│                       └── [1] Daun(simbol=147, frek=8,093)
└── [1] Node(frek=637,897)
    ├── [0] Node(frek=278,042)
    │   ├── [0] Node(frek=134,544)
    │   │   ├── [0] Node(frek=66,095)
    │   │   │   ├── [0] Node(frek=32,566)
    │   │   │   │   ├── [0] Daun(simbol=1, frek=16,184)
    │   │   │   │   └── [1] Node(frek=16,382)
    │   │   │   │       ├── [0] Daun(simbol=160, frek=8,174)
    │   │   │   │       └── [1] Daun(simbol=116, frek=8,208)
    │   │   │   └── [1] Node(frek=33,529)
    │   │   │       ├── [0] Node(frek=16,696)
    │   │   │       │   ├── [0] Node(frek=8,301)
    │   │   │       │   │   ├── [0] Node(frek=4,139)
    │   │   │       │   │   │   ├── [0] Daun(simbol=99, frek=2,066)
    │   │   │       │   │   │   └── [1] Node(frek=2,073)
    │   │   │       │   │   │       ├── [0] Daun(simbol=234, frek=1,033)
    │   │   │       │   │   │       └── [1] Daun(simbol=217, frek=1,040)
    │   │   │       │   │   └── [1] Daun(simbol=11, frek=4,162)
    │   │   │       │   └── [1] Node(frek=8,395)
    │   │   │       │       ├── [0] Node(frek=4,162)
    │   │   │       │       │   ├── [0] Daun(simbol=98, frek=2,077)
    │   │   │       │       │   └── [1] Daun(simbol=176, frek=2,085)
    │   │   │       │       └── [1] Node(frek=4,233)
    │   │   │       │           ├── [0] Daun(simbol=180, frek=2,102)
    │   │   │       │           └── [1] Daun(simbol=19, frek=2,131)
    │   │   │       └── [1] Daun(simbol=122, frek=16,833)
    │   │   └── [1] Node(frek=68,449)
    │   │       ├── [0] Node(frek=34,045)
    │   │       │   ├── [0] Node(frek=16,938)
    │   │       │   │   ├── [0] Daun(simbol=135, frek=8,414)
    │   │       │   │   └── [1] Daun(simbol=5, frek=8,524)
    │   │       │   └── [1] Node(frek=17,107)
    │   │       │       ├── [0] Daun(simbol=149, frek=8,549)
    │   │       │       └── [1] Daun(simbol=158, frek=8,558)
    │   │       └── [1] Node(frek=34,404)
    │   │           ├── [0] Node(frek=17,159)
    │   │           │   ├── [0] Daun(simbol=148, frek=8,565)
    │   │           │   └── [1] Daun(simbol=157, frek=8,594)
    │   │           └── [1] Node(frek=17,245)
    │   │               ├── [0] Daun(simbol=159, frek=8,618)
    │   │               └── [1] Node(frek=8,627)
    │   │                   ├── [0] Daun(simbol=109, frek=4,275)
    │   │                   └── [1] Node(frek=4,352)
    │   │                       ├── [0] Node(frek=2,166)
    │   │                       │   ├── [0] Node(frek=1,071)
    │   │                       │   │   ├── [0] Node(frek=531)
    │   │                       │   │   │   ├── [0] Node(frek=262)
    │   │                       │   │   │   │   ├── [0] Daun(simbol=250, frek=114)
    │   │                       │   │   │   │   └── [1] Node(frek=148)
    │   │                       │   │   │   │       ├── [0] Daun(simbol=252, frek=73)
    │   │                       │   │   │   │       └── [1] Node(frek=75)
    │   │                       │   │   │   │           ├── [0] Daun(simbol=255, frek=11)
    │   │                       │   │   │   │           └── [1] Daun(simbol=253, frek=64)
    │   │                       │   │   │   └── [1] Daun(simbol=248, frek=269)
    │   │                       │   │   └── [1] Daun(simbol=232, frek=540)
    │   │                       │   └── [1] Daun(simbol=216, frek=1,095)
    │   │                       └── [1] Daun(simbol=175, frek=2,186)
    │   └── [1] Node(frek=143,498)
    │       ├── [0] Node(frek=70,617)
    │       │   ├── [0] Node(frek=35,186)
    │       │   │   ├── [0] Node(frek=17,573)
    │       │   │   │   ├── [0] Daun(simbol=156, frek=8,775)
    │       │   │   │   └── [1] Daun(simbol=4, frek=8,798)
    │       │   │   └── [1] Node(frek=17,613)
    │       │   │       ├── [0] Daun(simbol=151, frek=8,799)
    │       │   │       └── [1] Daun(simbol=154, frek=8,814)
    │       │   └── [1] Node(frek=35,431)
    │       │       ├── [0] Daun(simbol=131, frek=17,696)
    │       │       └── [1] Node(frek=17,735)
    │       │           ├── [0] Daun(simbol=150, frek=8,858)
    │       │           └── [1] Daun(simbol=117, frek=8,877)
    │       └── [1] Node(frek=72,881)
    │           ├── [0] Node(frek=35,924)
    │           │   ├── [0] Node(frek=17,900)
    │           │   │   ├── [0] Node(frek=8,909)
    │           │   │   │   ├── [0] Node(frek=4,451)
    │           │   │   │   │   ├── [0] Daun(simbol=100, frek=2,216)
    │           │   │   │   │   └── [1] Daun(simbol=182, frek=2,235)
    │           │   │   │   └── [1] Daun(simbol=169, frek=4,458)
    │           │   │   └── [1] Node(frek=8,991)
    │           │   │       ├── [0] Daun(simbol=237, frek=4,489)
    │           │   │       └── [1] Daun(simbol=186, frek=4,502)
    │           │   └── [1] Node(frek=18,024)
    │           │       ├── [0] Daun(simbol=155, frek=9,007)
    │           │       └── [1] Node(frek=9,017)
    │           │           ├── [0] Node(frek=4,506)
    │           │           │   ├── [0] Daun(simbol=181, frek=2,247)
    │           │           │   └── [1] Daun(simbol=18, frek=2,259)
    │           │           └── [1] Daun(simbol=188, frek=4,511)
    │           └── [1] Node(frek=36,957)
    │               ├── [0] Node(frek=18,312)
    │               │   ├── [0] Daun(simbol=152, frek=9,131)
    │               │   └── [1] Daun(simbol=153, frek=9,181)
    │               └── [1] Node(frek=18,645)
    │                   ├── [0] Node(frek=9,271)
    │                   │   ├── [0] Node(frek=4,578)
    │                   │   │   ├── [0] Node(frek=2,272)
    │                   │   │   │   ├── [0] Daun(simbol=75, frek=1,133)
    │                   │   │   │   └── [1] Node(frek=1,139)
    │                   │   │   │       ├── [0] Daun(simbol=223, frek=548)
    │                   │   │   │       └── [1] Daun(simbol=224, frek=591)
    │                   │   │   └── [1] Daun(simbol=17, frek=2,306)
    │                   │   └── [1] Node(frek=4,693)
    │                   │       ├── [0] Node(frek=2,325)
    │                   │       │   ├── [0] Daun(simbol=72, frek=1,145)
    │                   │       │   └── [1] Daun(simbol=74, frek=1,180)
    │                   │       └── [1] Daun(simbol=101, frek=2,368)
    │                   └── [1] Daun(simbol=134, frek=9,374)
    └── [1] Node(frek=359,855)
        ├── [0] Node(frek=166,078)
        │   ├── [0] Node(frek=78,782)
        │   │   ├── [0] Node(frek=38,574)
        │   │   │   ├── [0] Daun(simbol=123, frek=19,183)
        │   │   │   └── [1] Node(frek=19,391)
        │   │   │       ├── [0] Node(frek=9,538)
        │   │   │       │   ├── [0] Daun(simbol=110, frek=4,734)
        │   │   │       │   └── [1] Node(frek=4,804)
        │   │   │       │       ├── [0] Node(frek=2,374)
        │   │   │       │       │   ├── [0] Daun(simbol=71, frek=1,182)
        │   │   │       │       │   └── [1] Daun(simbol=73, frek=1,192)
        │   │   │       │       └── [1] Node(frek=2,430)
        │   │   │       │           ├── [0] Daun(simbol=244, frek=1,203)
        │   │   │       │           └── [1] Daun(simbol=76, frek=1,227)
        │   │   │       └── [1] Node(frek=9,853)
        │   │   │           ├── [0] Daun(simbol=168, frek=4,925)
        │   │   │           └── [1] Daun(simbol=10, frek=4,928)
        │   │   └── [1] Node(frek=40,208)
        │   │       ├── [0] Node(frek=19,828)
        │   │       │   ├── [0] Node(frek=9,892)
        │   │       │   │   ├── [0] Daun(simbol=187, frek=4,944)
        │   │       │   │   └── [1] Node(frek=4,948)
        │   │       │   │       ├── [0] Daun(simbol=102, frek=2,460)
        │   │       │   │       └── [1] Daun(simbol=183, frek=2,488)
        │   │       │   └── [1] Daun(simbol=118, frek=9,936)
        │   │       └── [1] Node(frek=20,380)
        │   │           ├── [0] Node(frek=10,077)
        │   │           │   ├── [0] Node(frek=4,996)
        │   │           │   │   ├── [0] Daun(simbol=236, frek=2,496)
        │   │           │   │   └── [1] Node(frek=2,500)
        │   │           │   │       ├── [0] Daun(simbol=215, frek=1,247)
        │   │           │   │       └── [1] Daun(simbol=70, frek=1,253)
        │   │           │   └── [1] Node(frek=5,081)
        │   │           │       ├── [0] Node(frek=2,527)
        │   │           │       │   ├── [0] Node(frek=1,257)
        │   │           │       │   │   ├── [0] Daun(simbol=222, frek=598)
        │   │           │       │   │   └── [1] Node(frek=659)
        │   │           │       │   │       ├── [0] Daun(simbol=247, frek=322)
        │   │           │       │   │       └── [1] Node(frek=337)
        │   │           │       │   │           ├── [0] Daun(simbol=249, frek=159)
        │   │           │       │   │           └── [1] Node(frek=178)
        │   │           │       │   │               ├── [0] Daun(simbol=254, frek=79)
        │   │           │       │   │               └── [1] Daun(simbol=251, frek=99)
        │   │           │       │   └── [1] Daun(simbol=69, frek=1,270)
        │   │           │       └── [1] Node(frek=2,554)
        │   │           │           ├── [0] Daun(simbol=214, frek=1,274)
        │   │           │           └── [1] Daun(simbol=68, frek=1,280)
        │   │           └── [1] Node(frek=10,303)
        │   │               ├── [0] Daun(simbol=111, frek=5,149)
        │   │               └── [1] Node(frek=5,154)
        │   │                   ├── [0] Daun(simbol=190, frek=2,562)
        │   │                   └── [1] Node(frek=2,592)
        │   │                       ├── [0] Daun(simbol=65, frek=1,281)
        │   │                       └── [1] Daun(simbol=67, frek=1,311)
        │   └── [1] Node(frek=87,296)
        │       ├── [0] Node(frek=43,118)
        │       │   ├── [0] Node(frek=21,542)
        │       │   │   ├── [0] Node(frek=10,634)
        │       │   │   │   ├── [0] Node(frek=5,291)
        │       │   │   │   │   ├── [0] Daun(simbol=16, frek=2,639)
        │       │   │   │   │   └── [1] Daun(simbol=103, frek=2,652)
        │       │   │   │   └── [1] Daun(simbol=9, frek=5,343)
        │       │   │   └── [1] Node(frek=10,908)
        │       │   │       ├── [0] Node(frek=5,387)
        │       │   │       │   ├── [0] Node(frek=2,677)
        │       │   │       │   │   ├── [0] Daun(simbol=198, frek=1,329)
        │       │   │       │   │   └── [1] Daun(simbol=197, frek=1,348)
        │       │   │       │   └── [1] Node(frek=2,710)
        │       │   │       │       ├── [0] Daun(simbol=66, frek=1,354)
        │       │   │       │       └── [1] Daun(simbol=64, frek=1,356)
        │       │   │       └── [1] Node(frek=5,521)
        │       │   │           ├── [0] Daun(simbol=174, frek=2,740)
        │       │   │           └── [1] Node(frek=2,781)
        │       │   │               ├── [0] Daun(simbol=213, frek=1,389)
        │       │   │               └── [1] Daun(simbol=196, frek=1,392)
        │       │   └── [1] Daun(simbol=130, frek=21,576)
        │       └── [1] Node(frek=44,178)
        │           ├── [0] Daun(simbol=124, frek=22,018)
        │           └── [1] Node(frek=22,160)
        │               ├── [0] Node(frek=11,075)
        │               │   ├── [0] Daun(simbol=112, frek=5,523)
        │               │   └── [1] Daun(simbol=167, frek=5,552)
        │               └── [1] Daun(simbol=119, frek=11,085)
        └── [1] Node(frek=193,777)
            ├── [0] Node(frek=93,079)
            │   ├── [0] Node(frek=45,604)
            │   │   ├── [0] Node(frek=22,428)
            │   │   │   ├── [0] Daun(simbol=133, frek=11,206)
            │   │   │   └── [1] Node(frek=11,222)
            │   │   │       ├── [0] Node(frek=5,593)
            │   │   │       │   ├── [0] Daun(simbol=104, frek=2,794)
            │   │   │       │   └── [1] Node(frek=2,799)
            │   │   │       │       ├── [0] Daun(simbol=63, frek=1,397)
            │   │   │       │       └── [1] Daun(simbol=195, frek=1,402)
            │   │   │       └── [1] Node(frek=5,629)
            │   │   │           ├── [0] Node(frek=2,812)
            │   │   │           │   ├── [0] Daun(simbol=77, frek=1,405)
            │   │   │           │   └── [1] Daun(simbol=27, frek=1,407)
            │   │   │           └── [1] Node(frek=2,817)
            │   │   │               ├── [0] Daun(simbol=62, frek=1,407)
            │   │   │               └── [1] Node(frek=1,410)
            │   │   │                   ├── [0] Daun(simbol=233, frek=688)
            │   │   │                   └── [1] Daun(simbol=221, frek=722)
            │   │   └── [1] Node(frek=23,176)
            │   │       ├── [0] Node(frek=11,472)
            │   │       │   ├── [0] Node(frek=5,716)
            │   │       │   │   ├── [0] Node(frek=2,837)
            │   │       │   │   │   ├── [0] Daun(simbol=194, frek=1,412)
            │   │       │   │   │   └── [1] Daun(simbol=199, frek=1,425)
            │   │       │   │   └── [1] Node(frek=2,879)
            │   │       │   │       ├── [0] Daun(simbol=78, frek=1,434)
            │   │       │   │       └── [1] Daun(simbol=33, frek=1,445)
            │   │       │   └── [1] Daun(simbol=8, frek=5,756)
            │   │       └── [1] Node(frek=11,704)
            │   │           ├── [0] Node(frek=5,803)
            │   │           │   ├── [0] Daun(simbol=184, frek=2,896)
            │   │           │   └── [1] Node(frek=2,907)
            │   │           │       ├── [0] Daun(simbol=61, frek=1,450)
            │   │           │       └── [1] Daun(simbol=235, frek=1,457)
            │   │           └── [1] Node(frek=5,901)
            │   │               ├── [0] Node(frek=2,936)
            │   │               │   ├── [0] Daun(simbol=200, frek=1,465)
            │   │               │   └── [1] Daun(simbol=29, frek=1,471)
            │   │               └── [1] Node(frek=2,965)
            │   │                   ├── [0] Daun(simbol=31, frek=1,480)
            │   │                   └── [1] Daun(simbol=212, frek=1,485)
            │   └── [1] Node(frek=47,475)
            │       ├── [0] Daun(simbol=0, frek=23,313)
            │       └── [1] Node(frek=24,162)
            │           ├── [0] Node(frek=12,010)
            │           │   ├── [0] Node(frek=5,969)
            │           │   │   ├── [0] Node(frek=2,975)
            │           │   │   │   ├── [0] Daun(simbol=60, frek=1,487)
            │           │   │   │   └── [1] Node(frek=1,488)
            │           │   │   │       ├── [0] Daun(simbol=220, frek=731)
            │           │   │   │       └── [1] Daun(simbol=245, frek=757)
            │           │   │   └── [1] Node(frek=2,994)
            │           │   │       ├── [0] Daun(simbol=59, frek=1,494)
            │           │   │       └── [1] Daun(simbol=57, frek=1,500)
            │           │   └── [1] Node(frek=6,041)
            │           │       ├── [0] Daun(simbol=173, frek=3,019)
            │           │       └── [1] Daun(simbol=15, frek=3,022)
            │           └── [1] Node(frek=12,152)
            │               ├── [0] Daun(simbol=238, frek=6,068)
            │               └── [1] Node(frek=6,084)
            │                   ├── [0] Node(frek=3,026)
            │                   │   ├── [0] Daun(simbol=56, frek=1,506)
            │                   │   └── [1] Daun(simbol=28, frek=1,520)
            │                   └── [1] Node(frek=3,058)
            │                       ├── [0] Daun(simbol=203, frek=1,526)
            │                       └── [1] Daun(simbol=202, frek=1,532)
            └── [1] Node(frek=100,698)
                ├── [0] Node(frek=49,910)
                │   ├── [0] Node(frek=24,789)
                │   │   ├── [0] Node(frek=12,334)
                │   │   │   ├── [0] Daun(simbol=113, frek=6,167)
                │   │   │   └── [1] Node(frek=6,167)
                │   │   │       ├── [0] Daun(simbol=14, frek=3,073)
                │   │   │       └── [1] Node(frek=3,094)
                │   │   │           ├── [0] Daun(simbol=30, frek=1,547)
                │   │   │           └── [1] Daun(simbol=55, frek=1,547)
                │   │   └── [1] Node(frek=12,455)
                │   │       ├── [0] Node(frek=6,225)
                │   │       │   ├── [0] Node(frek=3,107)
                │   │       │   │   ├── [0] Daun(simbol=54, frek=1,549)
                │   │       │   │   └── [1] Daun(simbol=58, frek=1,558)
                │   │       │   └── [1] Node(frek=3,118)
                │   │       │       ├── [0] Daun(simbol=193, frek=1,558)
                │   │       │       └── [1] Daun(simbol=39, frek=1,560)
                │   │       └── [1] Daun(simbol=166, frek=6,230)
                │   └── [1] Node(frek=25,121)
                │       ├── [0] Node(frek=12,533)
                │       │   ├── [0] Node(frek=6,247)
                │       │   │   ├── [0] Node(frek=3,121)
                │       │   │   │   ├── [0] Daun(simbol=51, frek=1,560)
                │       │   │   │   └── [1] Daun(simbol=79, frek=1,561)
                │       │   │   └── [1] Node(frek=3,126)
                │       │   │       ├── [0] Daun(simbol=47, frek=1,562)
                │       │   │       └── [1] Daun(simbol=32, frek=1,564)
                │       │   └── [1] Node(frek=6,286)
                │       │       ├── [0] Node(frek=3,135)
                │       │       │   ├── [0] Daun(simbol=211, frek=1,566)
                │       │       │   └── [1] Daun(simbol=52, frek=1,569)
                │       │       └── [1] Node(frek=3,151)
                │       │           ├── [0] Daun(simbol=34, frek=1,572)
                │       │           └── [1] Daun(simbol=43, frek=1,579)
                │       └── [1] Daun(simbol=3, frek=12,588)
                └── [1] Node(frek=50,788)
                    ├── [0] Daun(simbol=129, frek=25,346)
                    └── [1] Node(frek=25,442)
                        ├── [0] Node(frek=12,658)
                        │   ├── [0] Daun(simbol=241, frek=6,309)
                        │   └── [1] Node(frek=6,349)
                        │       ├── [0] Node(frek=3,164)
                        │       │   ├── [0] Daun(simbol=204, frek=1,580)
                        │       │   └── [1] Daun(simbol=53, frek=1,584)
                        │       └── [1] Node(frek=3,185)
                        │           ├── [0] Daun(simbol=205, frek=1,589)
                        │           └── [1] Daun(simbol=208, frek=1,596)
                        └── [1] Daun(simbol=120, frek=12,784)
```

</details>

### Tabel Kode Huffman

#### Grayscale (L) (256 simbol unik)

15 simbol dengan frekuensi tertinggi:

| Simbol | Frekuensi | Panjang | Kode Huffman |
| :---: | ---: | :---: | :--- |
| 126 | 28,633 | 5 | `01000` |
| 127 | 28,355 | 5 | `00111` |
| 128 | 26,884 | 5 | `00100` |
| 125 | 25,529 | 5 | `00000` |
| 129 | 25,346 | 6 | `111110` |
| 0 | 23,313 | 6 | `111010` |
| 124 | 22,018 | 6 | `110110` |
| 130 | 21,576 | 6 | `110101` |
| 123 | 19,183 | 6 | `110000` |
| 131 | 17,696 | 6 | `101010` |
| 122 | 16,833 | 6 | `100011` |
| 1 | 16,184 | 6 | `100000` |
| 121 | 14,799 | 6 | `010111` |
| 132 | 13,693 | 6 | `001100` |
| 2 | 12,911 | 6 | `000011` |

<details>
<summary>Tabel Kode Lengkap Grayscale (L) (256 simbol)</summary>

| Simbol | Frekuensi | Panjang | Kode Huffman |
| :---: | ---: | :---: | :--- |
| 126 | 28,633 | 5 | `01000` |
| 127 | 28,355 | 5 | `00111` |
| 128 | 26,884 | 5 | `00100` |
| 125 | 25,529 | 5 | `00000` |
| 129 | 25,346 | 6 | `111110` |
| 0 | 23,313 | 6 | `111010` |
| 124 | 22,018 | 6 | `110110` |
| 130 | 21,576 | 6 | `110101` |
| 123 | 19,183 | 6 | `110000` |
| 131 | 17,696 | 6 | `101010` |
| 122 | 16,833 | 6 | `100011` |
| 1 | 16,184 | 6 | `100000` |
| 121 | 14,799 | 6 | `010111` |
| 132 | 13,693 | 6 | `001100` |
| 2 | 12,911 | 6 | `000011` |
| 120 | 12,784 | 7 | `1111111` |
| 3 | 12,588 | 7 | `1111011` |
| 133 | 11,206 | 7 | `1110000` |
| 119 | 11,085 | 7 | `1101111` |
| 118 | 9,936 | 7 | `1100101` |
| 134 | 9,374 | 7 | `1011111` |
| 153 | 9,181 | 7 | `1011101` |
| 152 | 9,131 | 7 | `1011100` |
| 155 | 9,007 | 7 | `1011010` |
| 117 | 8,877 | 7 | `1010111` |
| 150 | 8,858 | 7 | `1010110` |
| 154 | 8,814 | 7 | `1010011` |
| 151 | 8,799 | 7 | `1010010` |
| 4 | 8,798 | 7 | `1010001` |
| 156 | 8,775 | 7 | `1010000` |
| 159 | 8,618 | 7 | `1001110` |
| 157 | 8,594 | 7 | `1001101` |
| 148 | 8,565 | 7 | `1001100` |
| 158 | 8,558 | 7 | `1001011` |
| 149 | 8,549 | 7 | `1001010` |
| 5 | 8,524 | 7 | `1001001` |
| 135 | 8,414 | 7 | `1001000` |
| 116 | 8,208 | 7 | `1000011` |
| 160 | 8,174 | 7 | `1000010` |
| 147 | 8,093 | 7 | `0111111` |
| 146 | 7,973 | 7 | `0111101` |
| 144 | 7,827 | 7 | `0111010` |
| 161 | 7,783 | 7 | `0111001` |
| 240 | 7,771 | 7 | `0111000` |
| 136 | 7,762 | 7 | `0110111` |
| 145 | 7,719 | 7 | `0110101` |
| 162 | 7,524 | 7 | `0110011` |
| 115 | 7,424 | 7 | `0110010` |
| 142 | 7,409 | 7 | `0110000` |
| 137 | 7,406 | 7 | `0101101` |
| 163 | 7,376 | 7 | `0101100` |
| 6 | 7,369 | 7 | `0101011` |
| 143 | 7,358 | 7 | `0101010` |
| 141 | 7,272 | 7 | `0101000` |
| 138 | 7,208 | 7 | `0100110` |
| 140 | 7,114 | 7 | `0100101` |
| 139 | 7,071 | 7 | `0100100` |
| 164 | 6,907 | 7 | `0010111` |
| 114 | 6,710 | 7 | `0010100` |
| 165 | 6,637 | 7 | `0001101` |
| 7 | 6,504 | 7 | `0001010` |
| 239 | 6,483 | 7 | `0001000` |
| 241 | 6,309 | 8 | `11111100` |
| 166 | 6,230 | 8 | `11110011` |
| 113 | 6,167 | 8 | `11110000` |
| 238 | 6,068 | 8 | `11101110` |
| 8 | 5,756 | 8 | `11100101` |
| 167 | 5,552 | 8 | `11011101` |
| 112 | 5,523 | 8 | `11011100` |
| 9 | 5,343 | 8 | `11010001` |
| 111 | 5,149 | 8 | `11001110` |
| 187 | 4,944 | 8 | `11001000` |
| 10 | 4,928 | 8 | `11000111` |
| 168 | 4,925 | 8 | `11000110` |
| 110 | 4,734 | 8 | `11000100` |
| 188 | 4,511 | 8 | `10110111` |
| 186 | 4,502 | 8 | `10110011` |
| 237 | 4,489 | 8 | `10110010` |
| 169 | 4,458 | 8 | `10110001` |
| 109 | 4,275 | 8 | `10011110` |
| 11 | 4,162 | 8 | `10001001` |
| 108 | 3,954 | 8 | `01111001` |
| 12 | 3,934 | 8 | `01111000` |
| 170 | 3,914 | 8 | `01110110` |
| 189 | 3,803 | 8 | `01101000` |
| 242 | 3,689 | 8 | `01100010` |
| 107 | 3,659 | 8 | `01010011` |
| 171 | 3,651 | 8 | `01010010` |
| 185 | 3,396 | 8 | `00101101` |
| 106 | 3,373 | 8 | `00101100` |
| 13 | 3,372 | 8 | `00101010` |
| 172 | 3,322 | 8 | `00011100` |
| 105 | 3,228 | 8 | `00001010` |
| 14 | 3,073 | 9 | `111100010` |
| 15 | 3,022 | 9 | `111011011` |
| 173 | 3,019 | 9 | `111011010` |
| 184 | 2,896 | 9 | `111001100` |
| 104 | 2,794 | 9 | `111000100` |
| 174 | 2,740 | 9 | `110100110` |
| 103 | 2,652 | 9 | `110100001` |
| 16 | 2,639 | 9 | `110100000` |
| 190 | 2,562 | 9 | `110011110` |
| 236 | 2,496 | 9 | `110011000` |
| 183 | 2,488 | 9 | `110010011` |
| 102 | 2,460 | 9 | `110010010` |
| 101 | 2,368 | 9 | `101111011` |
| 17 | 2,306 | 9 | `101111001` |
| 18 | 2,259 | 9 | `101101101` |
| 181 | 2,247 | 9 | `101101100` |
| 182 | 2,235 | 9 | `101100001` |
| 100 | 2,216 | 9 | `101100000` |
| 175 | 2,186 | 9 | `100111111` |
| 19 | 2,131 | 9 | `100010111` |
| 180 | 2,102 | 9 | `100010110` |
| 176 | 2,085 | 9 | `100010101` |
| 98 | 2,077 | 9 | `100010100` |
| 99 | 2,066 | 9 | `100010000` |
| 243 | 2,039 | 9 | `011111011` |
| 179 | 2,028 | 9 | `011111010` |
| 21 | 1,991 | 9 | `011111001` |
| 97 | 1,978 | 9 | `011111000` |
| 83 | 1,976 | 9 | `011101111` |
| 191 | 1,957 | 9 | `011101110` |
| 20 | 1,956 | 9 | `011011011` |
| 177 | 1,940 | 9 | `011011010` |
| 178 | 1,931 | 9 | `011011001` |
| 84 | 1,923 | 9 | `011011000` |
| 85 | 1,918 | 9 | `011010011` |
| 96 | 1,913 | 9 | `011010010` |
| 95 | 1,840 | 9 | `011000110` |
| 86 | 1,827 | 9 | `010011111` |
| 82 | 1,823 | 9 | `010011110` |
| 94 | 1,816 | 9 | `010011101` |
| 87 | 1,783 | 9 | `001101111` |
| 23 | 1,749 | 9 | `001101110` |
| 88 | 1,743 | 9 | `001101100` |
| 93 | 1,743 | 9 | `001101101` |
| 91 | 1,736 | 9 | `001101011` |
| 22 | 1,734 | 9 | `001101010` |
| 81 | 1,729 | 9 | `001101001` |
| 90 | 1,723 | 9 | `001101000` |
| 206 | 1,688 | 9 | `001010111` |
| 207 | 1,684 | 9 | `001010110` |
| 92 | 1,679 | 9 | `000111111` |
| 44 | 1,678 | 9 | `000111110` |
| 89 | 1,677 | 9 | `000111101` |
| 24 | 1,673 | 9 | `000111100` |
| 38 | 1,667 | 9 | `000111011` |
| 80 | 1,662 | 9 | `000111010` |
| 49 | 1,657 | 9 | `000110011` |
| 50 | 1,656 | 9 | `000110010` |
| 35 | 1,646 | 9 | `000110001` |
| 192 | 1,636 | 9 | `000101111` |
| 25 | 1,634 | 9 | `000101101` |
| 36 | 1,634 | 9 | `000101110` |
| 37 | 1,632 | 9 | `000101100` |
| 201 | 1,630 | 9 | `000100111` |
| 45 | 1,622 | 9 | `000100110` |
| 48 | 1,621 | 9 | `000100101` |
| 40 | 1,619 | 9 | `000100100` |
| 41 | 1,616 | 9 | `000010110` |
| 42 | 1,616 | 9 | `000010111` |
| 26 | 1,609 | 9 | `000010011` |
| 209 | 1,603 | 9 | `000010010` |
| 46 | 1,598 | 9 | `000010001` |
| 210 | 1,597 | 9 | `000010000` |
| 208 | 1,596 | 10 | `1111110111` |
| 205 | 1,589 | 10 | `1111110110` |
| 53 | 1,584 | 10 | `1111110101` |
| 204 | 1,580 | 10 | `1111110100` |
| 43 | 1,579 | 10 | `1111010111` |
| 34 | 1,572 | 10 | `1111010110` |
| 52 | 1,569 | 10 | `1111010101` |
| 211 | 1,566 | 10 | `1111010100` |
| 32 | 1,564 | 10 | `1111010011` |
| 47 | 1,562 | 10 | `1111010010` |
| 79 | 1,561 | 10 | `1111010001` |
| 39 | 1,560 | 10 | `1111001011` |
| 51 | 1,560 | 10 | `1111010000` |
| 58 | 1,558 | 10 | `1111001001` |
| 193 | 1,558 | 10 | `1111001010` |
| 54 | 1,549 | 10 | `1111001000` |
| 30 | 1,547 | 10 | `1111000110` |
| 55 | 1,547 | 10 | `1111000111` |
| 202 | 1,532 | 10 | `1110111111` |
| 203 | 1,526 | 10 | `1110111110` |
| 28 | 1,520 | 10 | `1110111101` |
| 56 | 1,506 | 10 | `1110111100` |
| 57 | 1,500 | 10 | `1110110011` |
| 59 | 1,494 | 10 | `1110110010` |
| 60 | 1,487 | 10 | `1110110000` |
| 212 | 1,485 | 10 | `1110011111` |
| 31 | 1,480 | 10 | `1110011110` |
| 29 | 1,471 | 10 | `1110011101` |
| 200 | 1,465 | 10 | `1110011100` |
| 235 | 1,457 | 10 | `1110011011` |
| 61 | 1,450 | 10 | `1110011010` |
| 33 | 1,445 | 10 | `1110010011` |
| 78 | 1,434 | 10 | `1110010010` |
| 199 | 1,425 | 10 | `1110010001` |
| 194 | 1,412 | 10 | `1110010000` |
| 27 | 1,407 | 10 | `1110001101` |
| 62 | 1,407 | 10 | `1110001110` |
| 77 | 1,405 | 10 | `1110001100` |
| 195 | 1,402 | 10 | `1110001011` |
| 63 | 1,397 | 10 | `1110001010` |
| 196 | 1,392 | 10 | `1101001111` |
| 213 | 1,389 | 10 | `1101001110` |
| 64 | 1,356 | 10 | `1101001011` |
| 66 | 1,354 | 10 | `1101001010` |
| 197 | 1,348 | 10 | `1101001001` |
| 198 | 1,329 | 10 | `1101001000` |
| 67 | 1,311 | 10 | `1100111111` |
| 65 | 1,281 | 10 | `1100111110` |
| 68 | 1,280 | 10 | `1100110111` |
| 214 | 1,274 | 10 | `1100110110` |
| 69 | 1,270 | 10 | `1100110101` |
| 70 | 1,253 | 10 | `1100110011` |
| 215 | 1,247 | 10 | `1100110010` |
| 76 | 1,227 | 10 | `1100010111` |
| 244 | 1,203 | 10 | `1100010110` |
| 73 | 1,192 | 10 | `1100010101` |
| 71 | 1,182 | 10 | `1100010100` |
| 74 | 1,180 | 10 | `1011110101` |
| 72 | 1,145 | 10 | `1011110100` |
| 75 | 1,133 | 10 | `1011110000` |
| 216 | 1,095 | 10 | `1001111101` |
| 217 | 1,040 | 10 | `1000100011` |
| 234 | 1,033 | 10 | `1000100010` |
| 218 | 928 | 10 | `0100111001` |
| 219 | 839 | 10 | `0001100001` |
| 245 | 757 | 11 | `11101100011` |
| 220 | 731 | 11 | `11101100010` |
| 221 | 722 | 11 | `11100011111` |
| 233 | 688 | 11 | `11100011110` |
| 222 | 598 | 11 | `11001101000` |
| 224 | 591 | 11 | `10111100011` |
| 223 | 548 | 11 | `10111100010` |
| 232 | 540 | 11 | `10011111001` |
| 231 | 489 | 11 | `01100011111` |
| 246 | 474 | 11 | `01100011110` |
| 226 | 470 | 11 | `01100011101` |
| 225 | 458 | 11 | `01100011100` |
| 229 | 428 | 11 | `01001110001` |
| 230 | 427 | 11 | `01001110000` |
| 227 | 401 | 11 | `00011000001` |
| 228 | 400 | 11 | `00011000000` |
| 247 | 322 | 12 | `110011010010` |
| 248 | 269 | 12 | `100111110001` |
| 249 | 159 | 13 | `1100110100110` |
| 250 | 114 | 13 | `1001111100000` |
| 251 | 99 | 14 | `11001101001111` |
| 254 | 79 | 14 | `11001101001110` |
| 252 | 73 | 14 | `10011111000010` |
| 253 | 64 | 15 | `100111110000111` |
| 255 | 11 | 15 | `100111110000110` |

</details>

### Perbandingan `awal.bmp` dengan `hasil.bmp`: Huffman Lossless (Rasio 8.81%)

- **Status Histogram**: `IDENTIK (Citra Sama)`
- **File Gambar**: `output/perbandingan_huffman_tantangan_grayscale.png`

![Perbandingan L Huffman Lossless](perbandingan_huffman_tantangan_grayscale.png)
