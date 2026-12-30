"""Pengujian otomatis untuk Program Keuangan & Tabungan (Paket Lengkap Kelompok 3)."""

import io
import unittest
from unittest.mock import patch

import keuangan_tabungan as app


class TestKeuanganTabunganLengkap(unittest.TestCase):
    def setUp(self):
        self.saldo_awal = 1000000
        self.daftar_transaksi = [
            {
                "tanggal": "01-12-2026",
                "jenis": "Pemasukan",
                "kategori": "Gaji",
                "nominal": 4000000,
                "keterangan": "Gaji bulanan",
            },
            {
                "tanggal": "02-12-2026",
                "jenis": "Pengeluaran",
                "kategori": "Makanan",
                "nominal": 300000,
                "keterangan": "Belanja mingguan",
            },
            {
                "tanggal": "05-12-2026",
                "jenis": "Pengeluaran",
                "kategori": "Makanan",
                "nominal": 200000,
                "keterangan": "Makan bersama",
            },
            {
                "tanggal": "06-12-2026",
                "jenis": "Pengeluaran",
                "kategori": "Transportasi",
                "nominal": 100000,
                "keterangan": "Bensin",
            },
        ]
        self.daftar_target = [
            {"nama": "Beli Laptop", "target": 5000000, "terkumpul": 1500000},
            {"nama": "Liburan", "target": 2000000, "terkumpul": 500000},
        ]

    def test_format_rupiah(self):
        self.assertEqual(app.format_rupiah(0), "Rp 0")
        self.assertEqual(app.format_rupiah(500), "Rp 500")
        self.assertEqual(app.format_rupiah(15000), "Rp 15.000")
        self.assertEqual(app.format_rupiah(1500000), "Rp 1.500.000")
        self.assertEqual(app.format_rupiah(-250000), "-Rp 250.000")

    def test_progress_bar(self):
        self.assertEqual(app.buat_progress_bar(0, 10), "[----------]")
        self.assertEqual(app.buat_progress_bar(50, 10), "[#####-----]")
        self.assertEqual(app.buat_progress_bar(100, 10), "[##########]")
        self.assertEqual(app.buat_progress_bar(130, 10), "[##########]")

    def test_validasi_tanggal(self):
        self.assertTrue(app.validasi_format_tanggal("30-12-2026"))
        self.assertTrue(app.validasi_format_tanggal("01-01-2026"))
        self.assertFalse(app.validasi_format_tanggal("abc"))
        self.assertFalse(app.validasi_format_tanggal("32-12-2026"))
        self.assertFalse(app.validasi_format_tanggal("10-13-2026"))
        self.assertFalse(app.validasi_format_tanggal("30/12/2026"))

    def test_konsistensi_dua_pos_saldo(self):
        saldo_akhir = app.hitung_saldo_akhir(self.saldo_awal, self.daftar_transaksi)
        saldo_utama = app.hitung_saldo_utama(
            self.saldo_awal, self.daftar_transaksi, self.daftar_target
        )
        total_target = app.hitung_total_tabungan_target(self.daftar_target)

        self.assertEqual(saldo_akhir, 4400000)
        self.assertEqual(total_target, 2000000)
        self.assertEqual(saldo_utama, 2400000)
        self.assertEqual(saldo_utama + total_target, saldo_akhir)

    def test_pengeluaran_terbesar(self):
        kat, nominal = app.cari_pengeluaran_terbesar(self.daftar_transaksi)
        self.assertEqual(kat, "Makanan")
        self.assertEqual(nominal, 500000)

    def test_hapus_target_mengembalikan_saldo_utama(self):
        riwayat = []
        saldo_utama_sebelum = app.hitung_saldo_utama(
            self.saldo_awal, self.daftar_transaksi, self.daftar_target
        )
        # Hapus target ke-2 ('Liburan', terkumpul 500.000)
        with patch("builtins.input", side_effect=["2", "y"]), patch(
            "sys.stdout", io.StringIO()
        ):
            app.hapus_target_tabungan(self.daftar_target, riwayat)

        saldo_utama_sesudah = app.hitung_saldo_utama(
            self.saldo_awal, self.daftar_transaksi, self.daftar_target
        )
        self.assertEqual(len(self.daftar_target), 1)
        self.assertEqual(saldo_utama_sesudah, saldo_utama_sebelum + 500000)
        self.assertEqual(len(riwayat), 1)
        self.assertEqual(riwayat[0]["aksi"], "Tarik (Hapus Target)")

    def test_hapus_transaksi(self):
        # Hapus transaksi ke-4 (Pengeluaran Transportasi 100.000)
        with patch("builtins.input", side_effect=["4", "y"]), patch(
            "sys.stdout", io.StringIO()
        ):
            app.hapus_transaksi(
                self.saldo_awal, self.daftar_transaksi, self.daftar_target
            )

        self.assertEqual(len(self.daftar_transaksi), 3)
        self.assertEqual(
            app.hitung_saldo_akhir(self.saldo_awal, self.daftar_transaksi), 4500000
        )

    def test_alur_interaktif_demo_dan_hapus(self):
        # 9: Muat data contoh + Enter (jeda)
        # 5: Lihat kategori + 'y' (lihat rincian) + Enter (jeda)
        # 7: Laporan lengkap + Enter (jeda)
        # 8: Hapus transaksi 3 (Transportasi 150rb) + 'y' + Enter (jeda)
        # 4: Kelola target -> 5 (Hapus target 2 'Dana Darurat') + 'y' -> 0 (Kembali)
        # 6: Cek rincian saldo & target + Enter (jeda)
        # 0: Keluar
        masukan = [
            "9", "",
            "5", "y", "",
            "7", "",
            "8", "3", "y", "",
            "4", "5", "2", "y", "0",
            "6", "",
            "0",
        ]

        output_buf = io.StringIO()
        with patch("builtins.input", side_effect=masukan), patch(
            "sys.stdout", output_buf
        ):
            app.main()

        hasil = output_buf.getvalue()
        # Data contoh awal: Saldo Akhir 4.400.000, Target 3.000.000, Utama 1.400.000
        self.assertIn("Rp 4.400.000", hasil)
        self.assertIn("Makanan (Rp 550.000 / 40.7 %)", hasil)
        self.assertIn("28.4 % dari pemasukan", hasil)
        self.assertIn("[############--------] 60.0 %", hasil)
        # Setelah hapus Transportasi 150rb (+150rb) dan hapus target Dana Darurat (+1.2jt ke Utama):
        # Saldo Akhir = 4.550.000, Target = 1.800.000, Utama = 2.750.000
        self.assertIn("Saldo Utama (Tabungan Biasa) : Rp 2.750.000", hasil)
        self.assertIn("TOTAL SALDO AKHIR            : Rp 4.550.000", hasil)


if __name__ == "__main__":
    unittest.main(verbosity=2)
