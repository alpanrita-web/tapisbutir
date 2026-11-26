# TapisButir

Aplikasi web **100% client-side** untuk analisis kualitas butir soal: validitas butir, reliabilitas instrumen, tingkat kesukaran, daya beda, analisis distraktor, dan keputusan otomatis per butir.

---

## Cara Membuka di Browser

Aplikasi ini tidak memerlukan Node.js, npm, atau build step apapun.

### Opsi 1 — Langsung buka file (paling mudah)
Klik dua kali `index.html` di File Explorer, **atau** ketik di address bar browser:
```
file:///E:/project/tapisbutir/index.html
```

### Opsi 2 — Server lokal via PowerShell (port 5173)
```powershell
cd E:\project\tapisbutir
.\serve.ps1
# Buka: http://localhost:5173/
```

### Opsi 3 — Server lokal via Python
```bash
cd E:\project\tapisbutir
python serve.py
# Buka: http://localhost:5173/
```

---

## Unit Tests

Buka `test.html` di browser (file:// atau via server):
```
file:///E:/project/tapisbutir/test.html
```
Atau via server: `http://localhost:5173/test.html`

Test suite mencakup **10 kelompok / 50+ test case** yang memverifikasi:

| Suite | Isi |
|-------|-----|
| Statistik Dasar | mean, variance, Pearson r |
| r_tabel (criticalR) | df=1..200, α=0.05/0.01, 1/2 arah |
| Tingkat Kesukaran P | dikotomis & politomis, semua kategori |
| Daya Beda D | metode 50% & 27%, D negatif, politomis |
| KR-20 | verifikasi manual, Guttman, varTotals=0 |
| Cronbach's Alpha | manual k=2, corrected vs raw |
| Varians Nol | tidak crash, r=0, keputusan Ditolak |
| Analisis Distraktor | hitungan, status, peringatan dominan |
| Aturan Keputusan | Diterima/Direvisi/Ditolak semua cabang |
| Integrasi 20×10 | dikotomis + politomis end-to-end |

---

## Fitur Lengkap (sesuai SPEC.md)

| FR | Fitur | Status |
|----|-------|--------|
| FR-01 | Mode Dikotomis (PG/B-S) & Politomis (Uraian/Skala) | ✅ |
| FR-01 | Jumlah butir, jumlah opsi (3/4/5), α, arah uji, metode daya beda | ✅ |
| FR-01 | Corrected vs raw item-total correlation | ✅ |
| FR-02 | Konfigurasi kode, deskripsi, kunci/rentang per butir | ✅ |
| FR-03 | Tabel matriks responden interaktif (tambah/hapus/edit) | ✅ |
| FR-03 | Muat data contoh 20 responden × 10 butir (tiap mode) | ✅ |
| FR-03 | Unduh template CSV & impor CSV | ✅ |
| FR-04 | Validasi input (sel kosong, nilai invalid, N≥3) | ✅ |
| FR-04 | Penanganan varians nol (safe, tidak crash, peringatan) | ✅ |
| FR-05 | Validitas Pearson/point-biserial; r_tabel akurat df=N-2 | ✅ |
| FR-05 | Reliabilitas KR-20 (dikotomis) & Cronbach's α (politomis) | ✅ |
| FR-05 | Tingkat kesukaran P (dikotomis & politomis, 3 kategori) | ✅ |
| FR-05 | Daya beda D (50% & 27%, dikotomis & politomis, 5 kategori) | ✅ |
| FR-06 | Analisis distraktor A–E, klp atas/bawah, ambang 5% | ✅ |
| FR-06 | Status: Berfungsi Baik / Kurang Berfungsi / Tidak Dipilih / Dominan | ✅ |
| FR-07 | Keputusan otomatis Diterima/Direvisi/Ditolak + alasan singkat | ✅ |
| FR-07 | Filter keputusan + ringkasan jumlah per kategori | ✅ |
| FR-08 | Ekspor CSV hasil (semua metrik + distraktor) | ✅ |
| FR-08 | Cetak / simpan PDF (@media print, kontrol input tersembunyi) | ✅ |

---

## Stack Teknis

- **HTML5 + Vanilla JavaScript (ES2020)** — tidak ada framework, tidak ada build step
- **Tailwind CSS via CDN** — styling responsif
- **Semua kalkulasi di browser** — data tidak dikirim ke mana pun
- **Algoritma numerik**: incomplete beta function (Lentz CF), iterative beta inverse (Newton), log-gamma (Lanczos) — untuk r_tabel akurat tanpa lookup table
