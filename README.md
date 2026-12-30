# Program Pengelolaan Keuangan dan Tabungan Pribadi (Kelompok 3)

Program Python sederhana berbasis menu (CLI) **tanpa f-string** dan **tanpa import tambahan**, memakai model **2 pos keuangan** yang umum digunakan di aplikasi keuangan & bank digital:

1. **Saldo Utama (Tabungan Biasa)** — Menampung saldo awal, semua pemasukan, pengeluaran harian, dan menjadi sumber dana saat menyetor ke target tabungan.
2. **Tabungan Target (Multi-Target)** — Bisa membuat beberapa target tabungan sekaligus (misalnya *Beli Laptop*, *Dana Darurat*, *Liburan*) dengan setor/tarik terpisah dan persentase pencapaian masing-masing.

## Fitur Wajib yang Terpenuhi
1. **Input saldo awal** (masuk ke Saldo Utama / Tabungan Biasa).
2. **Mencatat transaksi pemasukan** (otomatis menambah Saldo Utama).
3. **Mencatat transaksi pengeluaran** (otomatis mengurangi Saldo Utama, dengan peringatan jika saldo utama kurang).
4. **Mengelompokkan transaksi berdasarkan kategori** (Pemasukan & Pengeluaran).
5. **Menghitung saldo akhir** (`Saldo Utama + Total Tabungan Target = Total Saldo Akhir`).
6. **Menentukan target tabungan** (tambah banyak target sekaligus & ubah nominal target di Menu 4).
7. **Menghitung persentase pencapaian target tabungan** (per masing-masing target dan total gabungan semua target).
8. **Menampilkan laporan transaksi dan ringkasan keuangan** (daftar transaksi, pengelompokan kategori, riwayat setor/tarik target, ringkasan keuangan + rincian 2 pos saldo, dan perkembangan tiap Tabungan Target).

## Konsep Python yang Digunakan
- **Variabel**: `saldo_awal`, `saldo_utama`, `saldo_akhir`, `pilihan`, `nominal`, `persentase`, dll.
- **List**: `daftar_transaksi`, `daftar_target`, `riwayat_target`, `KATEGORI_PEMASUKAN`, `KATEGORI_PENGELUARAN`.
- **Dictionary**: Struktur setiap transaksi, setiap target pada `daftar_target`, setiap mutasi pada `riwayat_target`, dan hasil `kelompokkan_kategori()`.
- **Perulangan**: `while True` (menu utama, submenu, validasi input) dan `for` (menghitung total, mengelompokkan kategori, menampilkan daftar target dan riwayat).
- **Percabangan**: `if / elif / else` (navigasi menu, validasi nominal & duplikat target, cek kecukupan saldo, notifikasi target tercapai, kondisi surplus/defisit, dan status progres target).
- **Fungsi**: Seluruh fitur dipisah ke dalam fungsi-fungsi modular.

## Cara Menjalankan
```bash
python keuangan_tabungan.py
```
