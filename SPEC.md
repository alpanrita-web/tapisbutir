# spec.md — TapisButir: Aplikasi Web Analisis Validitas & Kualitas Butir Soal

## 1. Ringkasan Produk
**TapisButir** adalah aplikasi web berbasis browser (*client-side*) untuk menganalisis validitas butir soal, reliabilitas instrumen, tingkat kesukaran, daya beda, efektivitas pengecoh (*distractor analysis*), serta rekomendasi keputusan tindak lanjut butir berdasarkan input butir soal dan jawaban responden. Seluruh pemrosesan data dan perhitungan statistik berjalan di sisi klien tanpa memerlukan instalasi perangkat lunak tambahan maupun pengiriman data sensitif ke server eksternal.

## 2. Pengguna & Skenario Utama
* **Dosen, guru, peneliti pendidikan, dan mahasiswa:** menguji kualitas instrumen tes atau angket/skala sebelum atau sesudah digunakan dalam pembelajaran maupun penelitian.
* **Alur utama:** mengatur jenis instrumen dan parameter uji → menginput konfigurasi butir soal → menginput atau mengunggah CSV jawaban responden → memvalidasi kelengkapan data → memeriksa ringkasan, tabel rekapitulasi butir, analisis distraktor, dan keputusan otomatis → mengunduh hasil (CSV) atau mencetak ringkasan.

## 3. Kebutuhan Fungsional (*Functional Requirements*)

### FR-01: Pengaturan Instrumen & Parameter Statistik
* Pengguna dapat memilih mode instrumen:
  * **Dikotomis (Pilihan Ganda / Benar-Salah):** skor butir `1` (sesuai kunci) dan `0` (tidak sesuai kunci).
  * **Politomis (Uraian / Skala Bertingkat):** skor numerik sesuai rentang skor minimum dan maksimum per butir.
* Pengguna dapat mengatur jumlah butir soal ($k$) serta jumlah opsi pilihan ganda (`3`, `4`, atau `5` opsi: `A`–`E`) untuk mode dikotomis.
* Pengguna dapat memilih taraf signifikansi ($\alpha$, misalnya `0.05` atau `0.01`) dan arah uji (`Dua Arah` atau `Satu Arah`) untuk penentuan nilai kritis $r_{\text{tabel}}$ dengan derajat bebas $df = N - 2$.
* Pengguna dapat memilih metode pembagian kelompok atas dan kelompok bawah untuk perhitungan daya beda:
  * **50% Atas / 50% Bawah** (umumnya untuk sampel kecil, misalnya $N \le 30$, dengan pembulatan jumlah anggota kelompok yang konsisten dan terdokumentasi).
  * **27% Atas / 27% Bawah** (umumnya untuk sampel lebih besar, misalnya $N > 30$).
* Untuk mode politomis, pengguna dapat memilih tampilan korelasi butir-total (*raw item-total correlation* atau *corrected item-total correlation* $r_{i(t-i)}$) sesuai kebutuhan analisis.

### FR-02: Input Butir Soal & Kunci / Rentang Skor
* Menyediakan form/tabel konfigurasi butir soal yang memuat:
  * Kode/nomor butir (contoh: `B1`, `B2`, ... atau label kustom).
  * Deskripsi/indikator soal (opsional).
  * **Mode dikotomis:** kunci jawaban valid sesuai jumlah opsi yang dipilih (contoh: `A`, `B`, `C`, `D`, atau `E`).
  * **Mode politomis:** skor minimum dan skor maksimum per butir (contoh: `1` sampai `4` atau `0` sampai `4`).

### FR-03: Input Jawaban Responden, Impor CSV & Data Contoh
* **Tabel matriks interaktif:** baris merepresentasikan responden (`R01`, `R02`, ...) dan kolom merepresentasikan butir soal (`B1`, `B2`, ...), dilengkapi fitur tambah/hapus baris responden serta pengisian langsung di browser.
* **Impor & unduh template CSV:** pengguna dapat mengunduh berkas *template* `.csv` sesuai mode soal serta mengunggah berkas `.csv` jawaban responden untuk mengisi matriks secara otomatis.
* **Muat data contoh:** menyediakan tombol satu klik untuk memuat dataset contoh (misalnya 20 responden dan 10 butir soal) agar pengujian dan demonstrasi dapat dilakukan langsung.

### FR-04: Validasi Data Input & Penanganan Kasus Tepi (*Edge Cases*)
* Sebelum perhitungan dijalankan, sistem memeriksa:
  * Adanya sel jawaban yang kosong atau tidak dikenali (bukan bagian dari opsi/kunci yang valid pada mode dikotomis, atau bukan angka valid dalam rentang min–maks pada mode politomis).
  * Ketidaksesuaian jumlah kolom jawaban dengan jumlah butir soal yang dikonfigurasi.
  * Jumlah responden minimal ($N \ge 3$ untuk perhitungan korelasi dan $r_{\text{tabel}}$ yang bermakna).
* **Penanganan varians nol / pembagian nol:** jika seluruh responden memiliki skor identik pada suatu butir (misalnya semua benar atau semua salah, sehingga varians butir sama dengan `0`) atau varians skor total sama dengan `0`, aplikasi tidak boleh mengalami *crash* atau menghasilkan `NaN` tanpa penjelasan; sistem harus menampilkan nilai aman (misalnya `0.000` atau `-`) dan catatan peringatan yang jelas.

### FR-05: Perhitungan Statistik Validitas, Reliabilitas, Kesukaran & Daya Beda
1. **Skor total responden ($Y_j$):** jumlah skor seluruh butir untuk responden ke-$j$.
2. **Validitas butir ($r_{\text{hitung}}$):**
   * **Mode dikotomis:** korelasi *product-moment* Pearson / *point-biserial* antara skor butir ($X_i$) dan skor total ($Y$):
     $$r_{xy} = \frac{N \sum X_i Y - \left(\sum X_i\right)\left(\sum Y\right)}{\sqrt{\left[N \sum X_i^2 - \left(\sum X_i\right)^2\right]\left[N \sum Y^2 - \left(\sum Y\right)^2\right]}}$$
   * **Mode politomis:** korelasi Pearson antara skor butir ($X_i$) dan skor total ($Y$) atau korelasi terkoreksi $r_{i(t-i)}$ (korelasi $X_i$ terhadap $Y - X_i$) sesuai pengaturan.
   * Bandingkan $r_{\text{hitung}}$ dengan $r_{\text{tabel}}$ untuk $df = N - 2$ dan $\alpha$ terpilih:
     * **Valid:** $r_{\text{hitung}} \ge r_{\text{tabel}}$
     * **Tidak Valid:** $r_{\text{hitung}} < r_{\text{tabel}}$
3. **Reliabilitas instrumen:**
   * **Mode dikotomis (KR-20):**
     $$r_{11} = \left(\frac{k}{k - 1}\right)\left(\frac{s_t^2 - \sum p_i q_i}{s_t^2}\right)$$
     dengan $k$ = jumlah butir, $p_i$ = proporsi menjawab benar pada butir ke-$i$, $q_i = 1 - p_i$, dan $s_t^2$ = varians skor total.
   * **Mode politomis (Cronbach's Alpha):**
     $$\alpha = \left(\frac{k}{k - 1}\right)\left(1 - \frac{\sum s_i^2}{s_t^2}\right)$$
     dengan $s_i^2$ = varians skor butir ke-$i$ dan $s_t^2$ = varians skor total.
4. **Tingkat kesukaran ($P$):**
   * **Mode dikotomis:**
     $$P = \frac{B}{N}$$
     dengan $B$ = jumlah responden menjawab benar pada butir tersebut dan $N$ = jumlah responden.
   * **Mode politomis:**
     $$P = \frac{\bar{X}_i}{\text{Skor Maksimum Butir}_i}$$
   * **Kategori tingkat kesukaran:**
     * $P > 0{,}70$: **Mudah**
     * $0{,}30 \le P \le 0{,}70$: **Sedang**
     * $P < 0{,}30$: **Sukar**
5. **Daya beda ($D$):**
   * Urutkan responden berdasarkan skor total dari tertinggi ke terendah, lalu bentuk kelompok atas dan kelompok bawah sesuai metode (`50%` atau `27%`).
   * **Mode dikotomis:**
     $$D = \frac{B_A}{J_A} - \frac{B_B}{J_B}$$
     dengan $B_A$ dan $B_B$ masing-masing adalah jumlah jawaban benar pada kelompok atas dan kelompok bawah, serta $J_A$ dan $J_B$ adalah ukuran masing-masing kelompok.
   * **Mode politomis:**
     $$D = \frac{\bar{X}_A - \bar{X}_B}{\text{Skor Maksimum Butir}_i}$$
   * **Kategori daya beda:**
     * $D \ge 0{,}70$: **Sangat Baik**
     * $0{,}40 \le D < 0{,}70$: **Baik**
     * $0{,}20 \le D < 0{,}40$: **Cukup**
     * $0{,}00 \le D < 0{,}20$: **Jelek**
     * $D < 0{,}00$: **Sangat Jelek / Dibuang**

### FR-06: Analisis Distraktor / Pengecoh (Mode Pilihan Ganda)
* Untuk setiap butir pilihan ganda, hitung jumlah dan persentase pemilih tiap opsi (`A`–`E` sesuai jumlah opsi) secara keseluruhan serta pada kelompok atas dan kelompok bawah.
* Evaluasi setiap opsi pengecoh (opsi selain kunci jawaban):
  * Dipilih oleh minimal **5%** dari total responden ($\ge 0{,}05 \times N$) dan tidak melebihi proporsi pemilih kunci jawaban → **Berfungsi Baik**.
  * Dipilih kurang dari **5%** tetapi lebih dari **0%** → **Kurang Berfungsi**.
  * Dipilih **0%** responden → **Tidak Dipilih**.
  * Jika suatu pengecoh dipilih lebih banyak daripada kunci jawaban → berikan penanda peringatan khusus bahwa pengecoh lebih dominan daripada kunci.

### FR-07: Aturan Keputusan Otomatis per Butir
Setiap butir diklasifikasikan otomatis ke salah satu keputusan berikut beserta alasan singkat yang jelas:

* **Mode Dikotomis / Pilihan Ganda:**
  1. **Diterima:** $r_{\text{hitung}} \ge r_{\text{tabel}}$, daya beda minimal **Cukup** ($D \ge 0{,}20$), tingkat kesukaran proporsional (idealnya $0{,}30 \le P \le 0{,}70$, atau kesukaran khusus dengan daya beda baik dan pengecoh berfungsi), serta pengecoh berfungsi baik tanpa ada pengecoh yang mengungguli kunci.
  2. **Direvisi:**
     * $r_{\text{hitung}} \ge r_{\text{tabel}}$, tetapi daya beda masih lemah ($0{,}00 \le D < 0{,}20$) atau tingkat kesukaran sangat ekstrem ($P > 0{,}85$ atau $P < 0{,}15$), **atau**
     * $r_{\text{hitung}} < r_{\text{tabel}}$ dengan daya beda minimal **Cukup** ($D \ge 0{,}20$) dan terdapat pengecoh yang kurang/tidak berfungsi atau distraktor terlalu menarik.
  3. **Ditolak:**
     * $r_{\text{hitung}} < r_{\text{tabel}}$ dan daya beda **Jelek / Sangat Jelek** ($D < 0{,}20$, terutama $D < 0{,}00$), **atau**
     * Varians butir sama dengan nol ($P = 1{,}00$ atau $P = 0{,}00$).

* **Mode Politomis / Uraian / Skala:**
  1. **Diterima:** $r_{\text{hitung}} \ge r_{\text{tabel}}$, daya beda memadai ($D \ge 0{,}20$), dan proporsi/tingkat kesukaran berada pada rentang wajar.
  2. **Direvisi:** $r_{\text{hitung}} \ge r_{\text{tabel}}$, tetapi daya beda rendah ($D < 0{,}20$) atau distribusi skor terlalu menumpuk di batas ekstrem—perlu penyempurnaan rubrik penskoran atau redaksi soal.
  3. **Ditolak:** $r_{\text{hitung}} < r_{\text{tabel}}$ dengan daya beda rendah/negatif ($D < 0{,}20$) atau varians butir sama dengan nol.

* **Tampilan & Filter:** tabel hasil menampilkan badge keputusan (`Diterima`, `Direvisi`, `Ditolak`), alasan singkat otomatis, ringkasan jumlah per keputusan, serta filter cepat (`Semua`, `Diterima`, `Direvisi`, `Ditolak`).

### FR-08: Ekspor Hasil & Cetak Ringkasan
* Menyediakan tombol **Unduh CSV Hasil** yang mengekspor rekapitulasi metrik per butir, status validitas, tingkat kesukaran, daya beda, keputusan otomatis, alasan keputusan, dan ringkasan distraktor (bila mode pilihan ganda).
* Menyediakan tombol **Cetak / Simpan PDF** dengan tata letak cetak (`@media print`) yang rapi agar kontrol input tersembunyi saat dicetak dan hasil analisis tampil jelas.

## 4. Format Standar Berkas CSV
Contoh struktur berkas CSV untuk jawaban responden mode pilihan ganda/dikotomis:

```csv
Responden,B1,B2,B3,B4,B5
R01,A,C,B,D,A
R02,A,B,B,D,C
R03,D,C,B,A,A