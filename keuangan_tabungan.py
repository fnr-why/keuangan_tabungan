# ==========================================================
# Program Pengelolaan Keuangan dan Tabungan Pribadi
# Kelompok 3
#
# Pembagian 2 Pos Keuangan:
#   1. Saldo Utama (Tabungan Biasa) -> Saldo awal, pemasukan,
#      pengeluaran harian, dan sumber setor ke target.
#   2. Tabungan Target (Multi-Target) -> Bisa membuat banyak
#      target tabungan sekaligus dengan progres masing-masing.
#
# Konsep Python: Variabel, List, Dictionary, Perulangan,
#                Percabangan, dan Fungsi (tanpa f-string)
# ==========================================================

# List kategori transaksi
KATEGORI_PEMASUKAN = ["Gaji", "Uang Saku", "Bonus", "Usaha", "Lainnya"]
KATEGORI_PENGELUARAN = [
    "Makanan",
    "Transportasi",
    "Pendidikan",
    "Tagihan",
    "Belanja",
    "Hiburan",
    "Lainnya",
]


# ----------------------------------------------------------
# Fungsi bantu input angka, tanggal, kategori, & pilih target
# ----------------------------------------------------------
def input_angka(pesan, boleh_nol=False):
    while True:
        teks = input(pesan)
        if teks.isdigit():
            angka = int(teks)
            if boleh_nol:
                return angka
            elif angka > 0:
                return angka
            else:
                print("Nominal harus lebih dari 0.")
        else:
            print("Input harus berupa angka bulat positif (contoh: 50000).")


def input_tanggal():
    tanggal = input("Tanggal (contoh 30-12-2026): ")
    if tanggal == "":
        return "-"
    return tanggal


def pilih_kategori(daftar_kategori):
    print("Pilih kategori:")
    nomor = 1
    for kat in daftar_kategori:
        print("  " + str(nomor) + ". " + kat)
        nomor = nomor + 1

    while True:
        pilihan = input("Masukkan nomor kategori: ")
        if pilihan.isdigit():
            indeks = int(pilihan)
            if indeks >= 1 and indeks <= len(daftar_kategori):
                hasil = daftar_kategori[indeks - 1]
                if hasil == "Lainnya":
                    kustom = input("Ketik nama kategori lainnya: ")
                    if kustom != "":
                        return kustom
                return hasil
        print("Nomor kategori tidak valid, coba lagi.")


def pilih_target(daftar_target):
    if len(daftar_target) == 0:
        print("Belum ada tabungan target. Buat target dulu di submenu 1.")
        return -1

    print("Daftar Tabungan Target:")
    nomor = 1
    for item in daftar_target:
        persen = hitung_persentase_target(item["terkumpul"], item["target"])
        print(
            "  "
            + str(nomor)
            + ". "
            + item["nama"]
            + " | Terkumpul: Rp "
            + str(item["terkumpul"])
            + " / Rp "
            + str(item["target"])
            + " ("
            + str(persen)
            + " %)"
        )
        nomor = nomor + 1

    while True:
        pilihan = input("Pilih nomor target (0 untuk batal): ")
        if pilihan == "0":
            return -1
        if pilihan.isdigit():
            indeks = int(pilihan)
            if indeks >= 1 and indeks <= len(daftar_target):
                return indeks - 1
        print("Nomor target tidak valid, coba lagi.")


# ----------------------------------------------------------
# Fungsi perhitungan saldo, kategori, & target tabungan
# ----------------------------------------------------------
def hitung_total_transaksi(daftar_transaksi, jenis):
    total = 0
    for t in daftar_transaksi:
        if t["jenis"] == jenis:
            total = total + t["nominal"]
    return total


def hitung_total_tabungan_target(daftar_target):
    total = 0
    for item in daftar_target:
        total = total + item["terkumpul"]
    return total


def hitung_total_nominal_target(daftar_target):
    total = 0
    for item in daftar_target:
        total = total + item["target"]
    return total


def hitung_saldo_akhir(saldo_awal, daftar_transaksi):
    # Total seluruh uang (Saldo Utama + Semua Tabungan Target)
    total_masuk = hitung_total_transaksi(daftar_transaksi, "Pemasukan")
    total_keluar = hitung_total_transaksi(daftar_transaksi, "Pengeluaran")
    return saldo_awal + total_masuk - total_keluar


def hitung_saldo_utama(saldo_awal, daftar_transaksi, daftar_target):
    # Saldo Utama (Tabungan Biasa) = Total Saldo Akhir - Semua Dana di Tabungan Target
    total_saldo = hitung_saldo_akhir(saldo_awal, daftar_transaksi)
    total_target = hitung_total_tabungan_target(daftar_target)
    return total_saldo - total_target


def hitung_persentase_target(terkumpul, nominal_target):
    if nominal_target <= 0:
        return 0.0
    if terkumpul <= 0:
        return 0.0
    persentase = (terkumpul / nominal_target) * 100
    return round(persentase, 2)


def tentukan_status_target(persentase):
    if persentase >= 100:
        return "Target Tercapai!"
    elif persentase >= 75:
        return "Hampir Tercapai, sedikit lagi!"
    elif persentase >= 50:
        return "Setengah Jalan, pertahankan!"
    elif persentase > 0:
        return "Baru Dimulai, terus menabung!"
    else:
        return "Belum ada dana terkumpul"


def kelompokkan_kategori(daftar_transaksi, jenis):
    kelompok = {}
    for t in daftar_transaksi:
        if t["jenis"] == jenis:
            kat = t["kategori"]
            if kat not in kelompok:
                kelompok[kat] = []
            kelompok[kat].append(t)
    return kelompok


# ----------------------------------------------------------
# Fitur 1: Input saldo awal
# ----------------------------------------------------------
def input_saldo_awal(saldo_awal):
    print("\n--- 1. INPUT / UBAH SALDO AWAL ---")
    print("Saldo awal saat ini: Rp", saldo_awal)
    saldo_baru = input_angka("Masukkan saldo awal baru (Rp): ", boleh_nol=True)
    print("Saldo awal berhasil disimpan ke Saldo Utama: Rp", saldo_baru)
    return saldo_baru


# ----------------------------------------------------------
# Fitur 2: Mencatat transaksi pemasukan
# ----------------------------------------------------------
def catat_pemasukan(daftar_transaksi):
    print("\n--- 2. CATAT TRANSAKSI PEMASUKAN ---")
    tanggal = input_tanggal()
    kategori = pilih_kategori(KATEGORI_PEMASUKAN)
    nominal = input_angka("Masukkan nominal pemasukan (Rp): ")
    keterangan = input("Keterangan: ")
    if keterangan == "":
        keterangan = "-"

    transaksi = {
        "tanggal": tanggal,
        "jenis": "Pemasukan",
        "kategori": kategori,
        "nominal": nominal,
        "keterangan": keterangan,
    }
    daftar_transaksi.append(transaksi)
    print("Pemasukan sebesar Rp", nominal, "berhasil masuk ke Saldo Utama!")


# ----------------------------------------------------------
# Fitur 3: Mencatat transaksi pengeluaran
# ----------------------------------------------------------
def catat_pengeluaran(saldo_awal, daftar_transaksi, daftar_target):
    print("\n--- 3. CATAT TRANSAKSI PENGELUARAN ---")
    saldo_utama = hitung_saldo_utama(saldo_awal, daftar_transaksi, daftar_target)
    total_target = hitung_total_tabungan_target(daftar_target)
    print("Saldo Utama (Tabungan Biasa) tersedia: Rp", saldo_utama)

    tanggal = input_tanggal()
    kategori = pilih_kategori(KATEGORI_PENGELUARAN)
    nominal = input_angka("Masukkan nominal pengeluaran (Rp): ")

    # Percabangan cek kecukupan Saldo Utama
    if nominal > saldo_utama:
        print("Peringatan: Pengeluaran melebihi Saldo Utama (Tabungan Biasa)!")
        if total_target > 0:
            print(
                "Info: Anda memiliki Rp "
                + str(total_target)
                + " di Tabungan Target (bisa ditarik lewat Menu 4 jika darurat)."
            )
        lanjut = input("Tetap catat pengeluaran ini? (y/n): ")
        if lanjut.lower() != "y":
            print("Transaksi pengeluaran dibatalkan.")
            return

    keterangan = input("Keterangan: ")
    if keterangan == "":
        keterangan = "-"

    transaksi = {
        "tanggal": tanggal,
        "jenis": "Pengeluaran",
        "kategori": kategori,
        "nominal": nominal,
        "keterangan": keterangan,
    }
    daftar_transaksi.append(transaksi)
    print("Pengeluaran sebesar Rp", nominal, "berhasil dicatat dari Saldo Utama!")


# ----------------------------------------------------------
# Fitur 6 & Kelola Tabungan Multi-Target (Menu 4)
# ----------------------------------------------------------
def tambah_target_tabungan(daftar_target):
    print("\n--- TAMBAH TARGET TABUNGAN BARU ---")
    nama = input("Nama tujuan tabungan (misal: Beli Laptop / Liburan): ")
    if nama == "":
        print("Nama tujuan tabungan tidak boleh kosong.")
        return

    # Cek agar nama target tidak duplikat
    for item in daftar_target:
        if item["nama"].lower() == nama.lower():
            print("Target dengan nama '" + nama + "' sudah ada.")
            return

    nominal = input_angka("Masukkan nominal target tabungan (Rp): ")
    target_baru = {
        "nama": nama,
        "target": nominal,
        "terkumpul": 0,
    }
    daftar_target.append(target_baru)
    print("Target tabungan '" + nama + "' sebesar Rp " + str(nominal) + " berhasil dibuat!")


def ubah_target_tabungan(daftar_target):
    print("\n--- UBAH NOMINAL TARGET TABUNGAN ---")
    indeks = pilih_target(daftar_target)
    if indeks == -1:
        return

    target = daftar_target[indeks]
    print("Target saat ini untuk '" + target["nama"] + "': Rp " + str(target["target"]))
    nominal_baru = input_angka("Masukkan nominal target baru (Rp): ")
    target["target"] = nominal_baru
    print("Target '" + target["nama"] + "' berhasil diubah menjadi Rp " + str(nominal_baru) + ".")


def setor_ke_target(saldo_awal, daftar_transaksi, daftar_target, riwayat_target):
    print("\n--- SETOR KE TABUNGAN TARGET ---")
    saldo_utama = hitung_saldo_utama(saldo_awal, daftar_transaksi, daftar_target)
    print("Saldo Utama (Tabungan Biasa) tersedia: Rp", saldo_utama)

    if saldo_utama <= 0:
        print("Saldo Utama tidak cukup untuk disetor ke tabungan target.")
        return

    indeks = pilih_target(daftar_target)
    if indeks == -1:
        return

    target = daftar_target[indeks]
    sisa = target["target"] - target["terkumpul"]
    if sisa > 0:
        print("Sisa menuju target '" + target["nama"] + "': Rp " + str(sisa))
    else:
        print("Info: Target '" + target["nama"] + "' sudah tercapai sebelumnya.")

    tanggal = input_tanggal()
    nominal = input_angka("Masukkan nominal setor ke '" + target["nama"] + "' (Rp): ")

    if nominal > saldo_utama:
        print("Gagal: Nominal setor melebihi Saldo Utama (Rp " + str(saldo_utama) + ").")
        return

    keterangan = input("Keterangan [Enter untuk 'Setor target']: ")
    if keterangan == "":
        keterangan = "Setor target"

    target["terkumpul"] = target["terkumpul"] + nominal
    riwayat_target.append(
        {
            "tanggal": tanggal,
            "aksi": "Setor",
            "nama_target": target["nama"],
            "nominal": nominal,
            "keterangan": keterangan,
        }
    )

    persen = hitung_persentase_target(target["terkumpul"], target["target"])
    print("Berhasil setor Rp", nominal, "dari Saldo Utama ke '" + target["nama"] + "'!")
    print(
        "Progres '"
        + target["nama"]
        + "': Rp "
        + str(target["terkumpul"])
        + " / Rp "
        + str(target["target"])
        + " ("
        + str(persen)
        + " %)"
    )
    if persen >= 100:
        print("Selamat! Target tabungan '" + target["nama"] + "' sudah TERCAPAI!")


def tarik_dari_target(daftar_target, riwayat_target):
    print("\n--- TARIK DARI TABUNGAN TARGET ---")
    indeks = pilih_target(daftar_target)
    if indeks == -1:
        return

    target = daftar_target[indeks]
    if target["terkumpul"] <= 0:
        print("Dana di target '" + target["nama"] + "' masih Rp 0.")
        return

    print("Dana tersedia di '" + target["nama"] + "': Rp " + str(target["terkumpul"]))
    print("Peringatan: Menarik dana ini akan mengurangi persentase pencapaian target.")
    konfirmasi = input("Lanjutkan penarikan ke Saldo Utama? (y/n): ")
    if konfirmasi.lower() != "y":
        print("Penarikan dibatalkan.")
        return

    tanggal = input_tanggal()
    nominal = input_angka("Masukkan nominal tarik ke Saldo Utama (Rp): ")

    if nominal > target["terkumpul"]:
        print(
            "Gagal: Nominal tarik melebihi dana target (Rp "
            + str(target["terkumpul"])
            + ")."
        )
        return

    keterangan = input("Keterangan [Enter untuk 'Tarik dana target']: ")
    if keterangan == "":
        keterangan = "Tarik dana target"

    target["terkumpul"] = target["terkumpul"] - nominal
    riwayat_target.append(
        {
            "tanggal": tanggal,
            "aksi": "Tarik",
            "nama_target": target["nama"],
            "nominal": nominal,
            "keterangan": keterangan,
        }
    )

    persen = hitung_persentase_target(target["terkumpul"], target["target"])
    print("Berhasil menarik Rp", nominal, "dari '" + target["nama"] + "' ke Saldo Utama.")
    print(
        "Sisa di '"
        + target["nama"]
        + "': Rp "
        + str(target["terkumpul"])
        + " ("
        + str(persen)
        + " %)"
    )


def menu_kelola_target(saldo_awal, daftar_transaksi, daftar_target, riwayat_target):
    while True:
        saldo_utama = hitung_saldo_utama(saldo_awal, daftar_transaksi, daftar_target)
        total_target = hitung_total_tabungan_target(daftar_target)

        print("\n------------------------------------------------------")
        print("  4. KELOLA TABUNGAN TARGET")
        print("------------------------------------------------------")
        print("Saldo Utama (Biasa) : Rp", saldo_utama)
        print(
            "Tabungan Target     : Rp "
            + str(total_target)
            + " ("
            + str(len(daftar_target))
            + " target)"
        )
        print("------------------------------------------------------")
        print("1. Tambah Target Tabungan Baru")
        print("2. Ubah Nominal Target")
        print("3. Setor ke Tabungan Target (dari Saldo Utama)")
        print("4. Tarik dari Tabungan Target (ke Saldo Utama)")
        print("5. Lihat Daftar Semua Target & Progres")
        print("0. Kembali ke Menu Utama")

        pilihan = input("Pilih submenu (0-5): ")
        if pilihan == "1":
            tambah_target_tabungan(daftar_target)
        elif pilihan == "2":
            ubah_target_tabungan(daftar_target)
        elif pilihan == "3":
            setor_ke_target(
                saldo_awal, daftar_transaksi, daftar_target, riwayat_target
            )
        elif pilihan == "4":
            tarik_dari_target(daftar_target, riwayat_target)
        elif pilihan == "5":
            tampilkan_daftar_target(daftar_target)
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 0 sampai 5.")


# ----------------------------------------------------------
# Fitur 4: Pengelompokan Transaksi per Kategori
# ----------------------------------------------------------
def tampilkan_per_kategori(daftar_transaksi, tampilkan_judul=True):
    if tampilkan_judul:
        print("\n======================================================")
        print("   PENGELOMPOKAN TRANSAKSI BERDASARKAN KATEGORI")
        print("======================================================")

    if len(daftar_transaksi) == 0:
        print("  Belum ada transaksi pemasukan atau pengeluaran.")
        return

    # Pemasukan
    print("  [Kategori Pemasukan]")
    kel_masuk = kelompokkan_kategori(daftar_transaksi, "Pemasukan")
    if len(kel_masuk) == 0:
        print("   - Belum ada pemasukan.")
    else:
        for kat in kel_masuk:
            total_kat = 0
            for item in kel_masuk[kat]:
                total_kat = total_kat + item["nominal"]
            print(
                "   - "
                + kat
                + " : "
                + str(len(kel_masuk[kat]))
                + " transaksi | Total: Rp "
                + str(total_kat)
            )

    # Pengeluaran
    print("  [Kategori Pengeluaran]")
    kel_keluar = kelompokkan_kategori(daftar_transaksi, "Pengeluaran")
    if len(kel_keluar) == 0:
        print("   - Belum ada pengeluaran.")
    else:
        for kat in kel_keluar:
            total_kat = 0
            for item in kel_keluar[kat]:
                total_kat = total_kat + item["nominal"]
            print(
                "   - "
                + kat
                + " : "
                + str(len(kel_keluar[kat]))
                + " transaksi | Total: Rp "
                + str(total_kat)
            )


# ----------------------------------------------------------
# Fitur 5 & 7: Rincian Saldo & Pencapaian Target Tabungan
# ----------------------------------------------------------
def tampilkan_daftar_target(daftar_target):
    if len(daftar_target) == 0:
        print("   Belum ada tabungan target yang dibuat.")
        return

    nomor = 1
    for item in daftar_target:
        persen = hitung_persentase_target(item["terkumpul"], item["target"])
        status = tentukan_status_target(persen)
        print("   " + str(nomor) + ". " + item["nama"])
        print("      Target      : Rp", item["target"])
        print("      Terkumpul   : Rp", item["terkumpul"])
        if item["terkumpul"] < item["target"]:
            print("      Sisa Target : Rp", item["target"] - item["terkumpul"])
        else:
            print("      Kelebihan   : Rp", item["terkumpul"] - item["target"])
        print("      Pencapaian  :", persen, "%")
        print("      Status      :", status)
        nomor = nomor + 1

    # Total gabungan seluruh target
    total_terkumpul = hitung_total_tabungan_target(daftar_target)
    total_target = hitung_total_nominal_target(daftar_target)
    persen_total = hitung_persentase_target(total_terkumpul, total_target)
    print("   --------------------------------------------------")
    print(
        "   Total Semua Target: Rp "
        + str(total_terkumpul)
        + " / Rp "
        + str(total_target)
        + " ("
        + str(persen_total)
        + " %)"
    )


def tampilkan_rincian_saldo_dan_target(saldo_awal, daftar_transaksi, daftar_target):
    saldo_utama = hitung_saldo_utama(saldo_awal, daftar_transaksi, daftar_target)
    total_target = hitung_total_tabungan_target(daftar_target)
    saldo_akhir = hitung_saldo_akhir(saldo_awal, daftar_transaksi)

    print("\n======================================================")
    print("    RINCIAN SALDO & PENCAPAIAN TARGET TABUNGAN")
    print("======================================================")
    print("  Saldo Utama (Tabungan Biasa) : Rp", saldo_utama)
    print(
        "  Total Tabungan Target        : Rp "
        + str(total_target)
        + " ("
        + str(len(daftar_target))
        + " target)"
    )
    print("  --------------------------------------------------")
    print("  TOTAL SALDO AKHIR            : Rp", saldo_akhir)

    print("\n  PROGRES MASING-MASING TABUNGAN TARGET:")
    tampilkan_daftar_target(daftar_target)
    print("======================================================")


# ----------------------------------------------------------
# Fitur 8: Laporan Keuangan & Perkembangan Tabungan Lengkap
# ----------------------------------------------------------
def tampilkan_laporan_lengkap(
    saldo_awal, daftar_transaksi, daftar_target, riwayat_target
):
    total_pemasukan = hitung_total_transaksi(daftar_transaksi, "Pemasukan")
    total_pengeluaran = hitung_total_transaksi(daftar_transaksi, "Pengeluaran")
    selisih = total_pemasukan - total_pengeluaran
    saldo_akhir = hitung_saldo_akhir(saldo_awal, daftar_transaksi)
    saldo_utama = hitung_saldo_utama(saldo_awal, daftar_transaksi, daftar_target)
    total_target = hitung_total_tabungan_target(daftar_target)

    print("\n======================================================")
    print("   LAPORAN KEUANGAN & PERKEMBANGAN TABUNGAN PRIBADI")
    print("                      KELOMPOK 3")
    print("======================================================")

    # Bagian 1: Daftar Transaksi
    print("\n1. DAFTAR TRANSAKSI (PEMASUKAN & PENGELUARAN):")
    if len(daftar_transaksi) == 0:
        print("   Belum ada transaksi.")
    else:
        nomor = 1
        for t in daftar_transaksi:
            print(
                "   "
                + str(nomor)
                + ". ["
                + t["tanggal"]
                + "] "
                + t["jenis"]
                + " - "
                + t["kategori"]
                + " : Rp "
                + str(t["nominal"])
                + " ("
                + t["keterangan"]
                + ")"
            )
            nomor = nomor + 1

    # Bagian 2: Pengelompokan per Kategori
    print("\n2. PENGELOMPOKAN TRANSAKSI PER KATEGORI:")
    tampilkan_per_kategori(daftar_transaksi, tampilkan_judul=False)

    # Bagian 3: Riwayat Setor / Tarik Tabungan Target
    print("\n3. RIWAYAT SETOR & TARIK TABUNGAN TARGET:")
    if len(riwayat_target) == 0:
        print("   Belum ada aktivitas setor/tarik tabungan target.")
    else:
        nomor = 1
        for r in riwayat_target:
            print(
                "   "
                + str(nomor)
                + ". ["
                + r["tanggal"]
                + "] "
                + r["aksi"]
                + " - "
                + r["nama_target"]
                + " : Rp "
                + str(r["nominal"])
                + " ("
                + r["keterangan"]
                + ")"
            )
            nomor = nomor + 1

    # Bagian 4: Ringkasan Keuangan & Rincian 2 Pos Saldo
    print("\n4. RINGKASAN KEUANGAN & RINCIAN SALDO:")
    print("   Saldo Awal                   : Rp", saldo_awal)
    print("   Total Pemasukan              : Rp", total_pemasukan)
    print("   Total Pengeluaran            : Rp", total_pengeluaran)
    print("   Selisih Arus Kas             : Rp", selisih)

    if selisih > 0:
        print("   Kondisi Keuangan             : Surplus (Pemasukan lebih besar)")
    elif selisih < 0:
        print("   Kondisi Keuangan             : Defisit (Pengeluaran lebih besar)")
    else:
        print("   Kondisi Keuangan             : Seimbang")

    print("   --------------------------------------------------")
    print("   Rincian Posisi Uang Saat Ini:")
    print("   - Saldo Utama (Tabungan Biasa) : Rp", saldo_utama)
    print(
        "   - Tabungan Target ("
        + str(len(daftar_target))
        + " target)   : Rp "
        + str(total_target)
    )
    print("   --------------------------------------------------")
    print("   TOTAL SALDO AKHIR            : Rp", saldo_akhir)

    # Bagian 5: Perkembangan Tabungan Target
    print("\n5. PERKEMBANGAN TABUNGAN TARGET:")
    tampilkan_daftar_target(daftar_target)
    print("======================================================")


# ----------------------------------------------------------
# Program Utama (Menu Interaktif)
# ----------------------------------------------------------
def main():
    # Variabel & struktur data utama
    saldo_awal = 0
    daftar_transaksi = []   # List dictionary transaksi pemasukan/pengeluaran
    daftar_target = []      # List dictionary beberapa tabungan target
    riwayat_target = []     # List dictionary riwayat setor/tarik tabungan target

    while True:
        saldo_utama = hitung_saldo_utama(saldo_awal, daftar_transaksi, daftar_target)
        total_target = hitung_total_tabungan_target(daftar_target)
        saldo_akhir = hitung_saldo_akhir(saldo_awal, daftar_transaksi)

        print("\n======================================================")
        print("   PENGELOLAAN KEUANGAN & TABUNGAN - KELOMPOK 3")
        print("======================================================")
        print("Saldo Utama (Biasa) : Rp", saldo_utama)
        print(
            "Tabungan Target     : Rp "
            + str(total_target)
            + " ("
            + str(len(daftar_target))
            + " target)"
        )
        print("Total Saldo Akhir   : Rp", saldo_akhir)
        print("------------------------------------------------------")
        print("1. Input / Ubah Saldo Awal")
        print("2. Catat Transaksi Pemasukan")
        print("3. Catat Transaksi Pengeluaran")
        print("4. Kelola Tabungan Target (Buat / Ubah / Setor / Tarik)")
        print("5. Lihat Pengelompokan Transaksi per Kategori")
        print("6. Cek Rincian Saldo & Pencapaian Target Tabungan")
        print("7. Tampilkan Laporan Keuangan Lengkap")
        print("0. Keluar")
        print("------------------------------------------------------")

        pilihan = input("Pilih menu (0-7): ")

        if pilihan == "1":
            saldo_awal = input_saldo_awal(saldo_awal)
        elif pilihan == "2":
            catat_pemasukan(daftar_transaksi)
        elif pilihan == "3":
            catat_pengeluaran(saldo_awal, daftar_transaksi, daftar_target)
        elif pilihan == "4":
            menu_kelola_target(
                saldo_awal, daftar_transaksi, daftar_target, riwayat_target
            )
        elif pilihan == "5":
            tampilkan_per_kategori(daftar_transaksi)
        elif pilihan == "6":
            tampilkan_rincian_saldo_dan_target(
                saldo_awal, daftar_transaksi, daftar_target
            )
        elif pilihan == "7":
            tampilkan_laporan_lengkap(
                saldo_awal, daftar_transaksi, daftar_target, riwayat_target
            )
        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan program ini!")
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 0 sampai 7.")


if __name__ == "__main__":
    main()
