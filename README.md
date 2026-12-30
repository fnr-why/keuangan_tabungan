# Program Pengelolaan Keuangan dan Tabungan Pribadi — Kelompok 3

Program Python berbasis CLI (**tanpa f-string** dan **tanpa library tambahan**) untuk mencatat pemasukan, pengeluaran, pengelompokan kategori, perhitungan saldo akhir, dan pemantauan perkembangan tabungan pribadi.

Program ini memakai model **2 pos keuangan** seperti aplikasi bank digital & keuangan pribadi:
1. **Saldo Utama (Tabungan Biasa)** — Menampung saldo awal, semua pemasukan, pengeluaran harian, dan menjadi sumber dana saat menyetor ke target tabungan.
2. **Tabungan Target (Multi-Target)** — Dapat membuat beberapa target tabungan sekaligus (misalnya *Beli Laptop*, *Dana Darurat*, *Liburan*) dengan setor, tarik, hapus target, progress bar, dan persentase pencapaian masing-masing.

---

## Identitas Kelompok 3

| No | Nama Lengkap | NIM |
| --- | --- | --- |
| 1 | Fanira Wahyu Mukti | `20261200054` |
| 2 | Kholid Abdullah | `20261200056` |
| 3 | Kamiila Rizka Herawati | `20261200061` |
| 4 | Tazkiya Aziza | `20261200072` |

---

## Daftar Fitur

### Fitur Wajib Tugas
1. **Input / Ubah Saldo Awal** — Masuk ke Saldo Utama disertai pengecekan agar perubahan tidak membuat saldo utama minus tanpa konfirmasi.
2. **Mencatat Transaksi Pemasukan** — Validasi tanggal (`DD-MM-YYYY`), pilihan kategori/kustom, nominal, dan keterangan.
3. **Mencatat Transaksi Pengeluaran** — Pengecekan otomatis kecukupan Saldo Utama dan informasi dana di Tabungan Target jika kas harian tidak cukup.
4. **Mengelompokkan Transaksi Berdasarkan Kategori** — Jumlah transaksi, subtotal, persentase porsi tiap kategori, serta opsi melihat rincian transaksi di dalamnya.
5. **Menghitung Saldo Akhir** — Konsisten di dua pos: `Saldo Utama (Tabungan Biasa) + Total Tabungan Target = Total Saldo Akhir`.
6. **Menentukan Target Tabungan (Multi-Target)** — Tambah banyak target, ubah nominal target, setor dari Saldo Utama, tarik kembali ke Saldo Utama, serta hapus target *(dana yang tersisa otomatis kembali ke Saldo Utama)*.
7. **Menghitung Persentase Pencapaian Target Tabungan** — Persentase per target, progress bar teks (`[############--------]`), status pencapaian, serta progres gabungan semua target.
8. **Menampilkan Laporan Transaksi & Ringkasan Keuangan** — Laporan 5 bagian lengkap disertai analisa **kategori pengeluaran terbesar** dan **rasio pengeluaran terhadap pemasukan**.

### Fitur Pendukung Tambahan
- Format mata uang Rupiah bertitik (`Rp 1.500.000`).
- **Hapus Transaksi** jika ada kesalahan input.
- **Muat Data Contoh (Menu 9)** untuk memudahkan demo presentasi dalam 1 klik.
- Jeda *Tekan Enter* agar laporan nyaman dibaca di terminal.

---

## Alur Program (Flowchart)

```mermaid
flowchart TD
    A(["Mulai"]) --> B["Inisialisasi saldo_awal, daftar_transaksi, daftar_target, riwayat_target"]
    B --> C["Tampilkan Ringkasan 2 Pos Saldo & Menu Utama (0-9)"]
    C --> D{"Pilihan Menu?"}
    D -->|"1"| M1["Input / Ubah Saldo Awal"]
    D -->|"2"| M2["Catat Pemasukan -> Tambah ke Saldo Utama"]
    D -->|"3"| M3["Catat Pengeluaran -> Cek & Kurangi Saldo Utama"]
    D -->|"4"| M4["Kelola Tabungan Multi-Target (Buat/Ubah/Setor/Tarik/Hapus)"]
    D -->|"5"| M5["Kelompokkan Transaksi per Kategori + Rincian"]
    D -->|"6"| M6["Cek Rincian Saldo & Persentase Tiap Target"]
    D -->|"7"| M7["Tampilkan Laporan Keuangan & Analisa Lengkap"]
    D -->|"8"| M8["Hapus Transaksi"]
    D -->|"9"| M9["Muat Data Contoh (Demo)"]
    D -->|"0"| Z(["Selesai"])
    M1 --> C
    M2 --> C
    M3 --> C
    M4 --> C
    M5 --> C
    M6 --> C
    M7 --> C
    M8 --> C
    M9 --> C
```

---

## Pemetaan Konsep Python

| Konsep Python | Contoh Implementasi di `keuangan_tabungan.py` |
| --- | --- |
| **Variabel** | `saldo_awal`, `saldo_utama`, `saldo_akhir`, `total_pemasukan`, `total_pengeluaran`, `persentase`, `pilihan` |
| **List** | `daftar_transaksi`, `daftar_target`, `riwayat_target`, `KATEGORI_PEMASUKAN`, `KATEGORI_PENGELUARAN` |
| **Dictionary** | Struktur setiap transaksi (`tanggal`, `jenis`, `kategori`, `nominal`, `keterangan`), setiap target (`nama`, `target`, `terkumpul`), riwayat target, dan hasil `kelompokkan_kategori()` |
| **Perulangan** | `while True` (menu utama, submenu, validasi input, `format_rupiah`) dan `for` (akumulasi total, pengelompokan kategori, pencarian pengeluaran terbesar, cetak laporan) |
| **Percabangan** | `if / elif / else` (navigasi menu, validasi nominal & tanggal, cek kecukupan saldo, deteksi target tercapai 100%, kondisi Surplus/Defisit/Seimbang, dan status progres) |
| **Fungsi** | Modularisasi ke fungsi-fungsi khusus seperti `format_rupiah()`, `buat_progress_bar()`, `hitung_saldo_akhir()`, `hitung_saldo_utama()`, `kelompokkan_kategori()`, `cari_pengeluaran_terbesar()`, `tampilkan_laporan_lengkap()` |

---

## Contoh Output Laporan Lengkap (Menu 7)

```text
==========================================================
    LAPORAN KEUANGAN & PERKEMBANGAN TABUNGAN PRIBADI
                       KELOMPOK 3
==========================================================

4. RINGKASAN & ANALISA KEUANGAN:
   Saldo Awal                     : Rp 1.000.000
   Total Pemasukan                : Rp 4.750.000
   Total Pengeluaran              : Rp 1.350.000
   Selisih Arus Kas               : Rp 3.400.000
   Kondisi Keuangan               : Surplus (Pemasukan lebih besar)
   Rasio Pengeluaran              : 28.4 % dari pemasukan
   Pengeluaran Terbesar           : Makanan (Rp 550.000 / 40.7 %)
   ------------------------------------------------------
   Rincian Posisi Uang Saat Ini:
   - Saldo Utama (Tabungan Biasa) : Rp 1.400.000
   - Tabungan Target (2 target)   : Rp 3.000.000
   ------------------------------------------------------
   TOTAL SALDO AKHIR              : Rp 4.400.000

5. PERKEMBANGAN TABUNGAN TARGET:
   1. Beli Laptop
      Target      : Rp 5.000.000
      Terkumpul   : Rp 1.800.000
      Sisa Target : Rp 3.200.000
      Pencapaian  : [#######-------------] 36.0 %
      Status      : Baru Dimulai, terus menabung!
   2. Dana Darurat
      Target      : Rp 2.000.000
      Terkumpul   : Rp 1.200.000
      Sisa Target : Rp 800.000
      Pencapaian  : [############--------] 60.0 %
      Status      : Setengah Jalan, pertahankan!
   ------------------------------------------------------
   Total Semua Target: Rp 3.000.000 / Rp 7.000.000
   Progres Gabungan  : [########------------] 42.86 %
==========================================================
```

---

## Cara Menjalankan

```bash
python keuangan_tabungan.py
```

Untuk menjalankan pengujian otomatis:

```bash
python test_keuangan_tabungan.py
```
