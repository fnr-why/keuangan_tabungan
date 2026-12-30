"""Pengujian otomatis untuk Program Keuangan & Tabungan (Saldo Utama + Multi-Target)."""

import io
import unittest
from unittest.mock import patch

import keuangan_tabungan as app


class TestKeuanganTabunganDuaPos(unittest.TestCase):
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

    def test_konsistensi_dua_pos_saldo(self):
        saldo_akhir = app.hitung_saldo_akhir(self.saldo_awal, self.daftar_transaksi)
        saldo_utama = app.hitung_saldo_utama(
            self.saldo_awal, self.daftar_transaksi, self.daftar_target
        )
        total_target = app.hitung_total_tabungan_target(self.daftar_target)

        # Total saldo: 1.000.000 + 4.000.000 - 600.000 = 4.400.000
        self.assertEqual(saldo_akhir, 4400000)
        # Tabungan target: 1.500.000 + 500.000 = 2.000.000
        self.assertEqual(total_target, 2000000)
        # Saldo utama (tabungan biasa): 4.400.000 - 2.000.000 = 2.400.000
        self.assertEqual(saldo_utama, 2400000)
        # Saldo Utama + Tabungan Target selalu sama dengan Total Saldo Akhir
        self.assertEqual(saldo_utama + total_target, saldo_akhir)

    def test_kelompokkan_kategori(self):
        kel_keluar = app.kelompokkan_kategori(self.daftar_transaksi, "Pengeluaran")
        self.assertEqual(len(kel_keluar["Makanan"]), 2)
        self.assertEqual(len(kel_keluar["Transportasi"]), 1)
        self.assertNotIn("Gaji", kel_keluar)

    def test_persentase_dan_status_tiap_target(self):
        p1 = app.hitung_persentase_target(1500000, 5000000)
        p2 = app.hitung_persentase_target(2000000, 2000000)
        p3 = app.hitung_persentase_target(1600000, 2000000)

        self.assertEqual(p1, 30.0)
        self.assertEqual(p2, 100.0)
        self.assertEqual(p3, 80.0)

        self.assertIn("Baru Dimulai", app.tentukan_status_target(p1))
        self.assertIn("Tercapai", app.tentukan_status_target(p2))
        self.assertIn("Hampir Tercapai", app.tentukan_status_target(p3))
        self.assertIn("Belum ada dana", app.tentukan_status_target(0.0))

    def test_alur_interaktif_lengkap(self):
        # 1: Input saldo awal = 1000000
        # 2: Pemasukan Gaji = 3500000
        # 3: Pengeluaran Makanan = 500000 -> Total Saldo = 4000000
        # 4: Kelola Tabungan Target:
        #    - 1: Tambah 'Beli Laptop' (5000000)
        #    - 1: Tambah 'Dana Darurat' (2000000)
        #    - 3: Setor target 1 (Beli Laptop) = 1500000
        #    - 3: Setor target 2 (Dana Darurat) = 800000
        #    - 4: Tarik dari target 2 (Dana Darurat, konfirmasi 'y') = 300000 -> sisa 500000
        #    - 0: Kembali
        #    -> Tabungan Target = 2000000, Saldo Utama = 2000000, Total = 4000000
        # 5: Lihat per kategori
        # 6: Cek rincian saldo & target
        # 7: Laporan lengkap
        # 0: Keluar
        masukan = [
            "1", "1000000",
            "2", "30-12-2026", "1", "3500000", "Gaji bulanan",
            "3", "30-12-2026", "1", "500000", "Belanja bulanan",
            "4",
            "1", "Beli Laptop", "5000000",
            "1", "Dana Darurat", "2000000",
            "3", "1", "30-12-2026", "1500000", "Tabung laptop",
            "3", "2", "30-12-2026", "800000", "Tabung darurat",
            "4", "2", "y", "30-12-2026", "300000", "Keperluan mendadak",
            "0",
            "5",
            "6",
            "7",
            "0",
        ]

        output_buf = io.StringIO()
        with patch("builtins.input", side_effect=masukan), patch(
            "sys.stdout", output_buf
        ):
            app.main()

        hasil = output_buf.getvalue()
        self.assertIn("Saldo Utama (Tabungan Biasa) : Rp 2000000", hasil)
        self.assertIn("Tabungan Target (2 target)   : Rp 2000000", hasil)
        self.assertIn("TOTAL SALDO AKHIR            : Rp 4000000", hasil)
        self.assertIn("Beli Laptop", hasil)
        self.assertIn("Dana Darurat", hasil)
        self.assertIn("30.0 %", hasil)   # 1.5jt / 5jt
        self.assertIn("25.0 %", hasil)   # 500rb / 2jt
        self.assertIn("28.57 %", hasil)  # Total gabungan: 2jt / 7jt


if __name__ == "__main__":
    unittest.main(verbosity=2)
