# ==========================================================
# Program Pengelolaan Keuangan dan Tabungan Pribadi
# Kelompok 3:
#   1. Fanira Wahyu Mukti      (20261200054)
#   2. Kholid Abdullah         (20261200056)
#   3. Kamiila Rizka Herawati  (20261200061)
#   4. Tazkiya Aziza           (20261200072)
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
# Fungsi bantu format tampilan & jeda
# ----------------------------------------------------------
def format_rupiah(angka):
    # Memformat angka menjadi format Rupiah bertitik (contoh: Rp 1.500.000)
    negatif = False
    if angka < 0:
        negatif = True
        angka = -angka

    teks = str(int(angka))
    hasil = ""
    hitung = 0
    indeks = len(teks) - 1

    while indeks >= 0:
        if hitung == 3:
            hasil = "." + hasil
            hitung = 0
        hasil = teks[indeks] + hasil
        hitung = hitung + 1
        indeks = indeks - 1

    if negatif:
        return "-Rp " + hasil
    return "Rp " + hasil


def buat_progress_bar(persentase, panjang=20):
    # Membuat progress bar teks (contoh: [############--------])
    if persentase < 0:
        persen_bar = 0
    elif persentase > 100:
        persen_bar = 100
    else:
        persen_bar = persentase

    terisi = int((persen_bar / 100) * panjang)
    kosong = panjang - terisi
    return "[" + ("#" * terisi) + ("-" * kosong) + "]"


def jeda():
    input("\nTekan Enter untuk kembali ke menu...")


# ----------------------------------------------------------
# Fungsi bantu input angka, tanggal, kategori, & pilih target
# ----------------------------------------------------------
def input_angka(pesan, boleh_nol=False):
    while True:
        teks = input(pesan).strip()
        if teks.isdigit():
            angka = int(teks)
            if boleh_nol:
                return angka
            elif angka > 0:
                return angka
            else:
                print("Nominal harus lebih dari 0.")
        else:
            print("Input harus berupa angka bulat positif tanpa titik (contoh: 50000).")


def validasi_format_tanggal(tanggal):
    # Cek format DD-MM-YYYY sederhana tanpa library tambahan
    if len(tanggal) != 10:
        return False
    if tanggal[2] != "-" or tanggal[5] != "-":
        return False

    hari_teks = tanggal[0:2]
    bulan_teks = tanggal[3:5]
    tahun_teks = tanggal[6:10]

    if not (hari_teks.isdigit() and bulan_teks.isdigit() and tahun_teks.isdigit()):
        return False

    hari = int(hari_teks)
    bulan = int(bulan_teks)
    tahun = int(tahun_teks)

    if hari < 1 or hari > 31:
        return False
    if bulan < 1 or bulan > 12:
        return False
    if tahun < 1900:
        return False

    return True


def input_tanggal():
    while True:
        tanggal = input("Tanggal (DD-MM-YYYY, contoh 30-12-2026) [Enter untuk '-']: ").strip()
        if tanggal == "":
            return "-"
        if validasi_format_tanggal(tanggal):
            return tanggal
        print("Format tanggal tidak valid. Gunakan DD-MM-YYYY (contoh: 30-12-2026).")


def pilih_kategori(daftar_kategori):
    print("Pilih kategori:")
    nomor = 1
    for kat in daftar_kategori:
        print("  " + str(nomor) + ". " + kat)
        nomor = nomor + 1

    while True:
        pilihan = input("Masukkan nomor kategori: ").strip()
        if pilihan.isdigit():
            indeks = int(pilihan)
            if indeks >= 1 and indeks <= len(daftar_kategori):
                hasil = daftar_kategori[indeks - 1]
                if hasil == "Lainnya":
                    kustom = input("Ketik nama kategori lainnya: ").strip()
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
            + " | Terkumpul: "
            + format_rupiah(item["terkumpul"])
            + " / "
            + format_rupiah(item["target"])
            + " ("
            + str(persen)
            + " %)"
        )
        nomor = nomor + 1

    while True:
        pilihan = input("Pilih nomor target (0 untuk batal): ").strip()
        if pilihan == "0":
            return -1
        if pilihan.isdigit():
            indeks = int(pilihan)
            if indeks >= 1 and indeks <= len(daftar_target):
                return indeks - 1
        print("Nomor target tidak valid, coba lagi.")


# ----------------------------------------------------------
# Fungsi perhitungan saldo, kategori, analisa, & target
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


def cari_pengeluaran_terbesar(daftar_transaksi):
    # Mencari kategori dengan total pengeluaran tertinggi
    kel_keluar = kelompokkan_kategori(daftar_transaksi, "Pengeluaran")
    kategori_terbesar = ""
    nominal_terbesar = 0

    for kat in kel_keluar:
        total_kat = 0
        for item in kel_keluar[kat]:
            total_kat = total_kat + item["nominal"]
        if total_kat > nominal_terbesar:
            nominal_terbesar = total_kat
            kategori_terbesar = kat

    return kategori_terbesar, nominal_terbesar


# ----------------------------------------------------------
# Fitur 1: Input / Ubah Saldo Awal
# ----------------------------------------------------------
def input_saldo_awal(saldo_awal, daftar_transaksi, daftar_target):
    print("\n--- 1. INPUT / UBAH SALDO AWAL ---")
    print("Saldo awal saat ini: " + format_rupiah(saldo_awal))
    saldo_baru = input_angka("Masukkan saldo awal baru (Rp): ", boleh_nol=True)

    # Cek apakah saldo baru membuat Saldo Utama menjadi negatif
    saldo_utama_baru = hitung_saldo_utama(saldo_baru, daftar_transaksi, daftar_target)
    if saldo_utama_baru < 0:
        print(
            "Peringatan: Saldo Utama akan menjadi minus ("
            + format_rupiah(saldo_utama_baru)
            + ") karena sudah ada pengeluaran atau dana di Tabungan Target."
        )
        konfirmasi = input("Tetap ubah saldo awal? (y/n): ").strip().lower()
        if konfirmasi != "y":
            print("Perubahan saldo awal dibatalkan.")
            return saldo_awal

    print("Saldo awal berhasil disimpan ke Saldo Utama: " + format_rupiah(saldo_baru))
    return saldo_baru


# ----------------------------------------------------------
# Fitur 2: Mencatat Transaksi Pemasukan
# ----------------------------------------------------------
def catat_pemasukan(daftar_transaksi):
    print("\n--- 2. CATAT TRANSAKSI PEMASUKAN ---")
    tanggal = input_tanggal()
    kategori = pilih_kategori(KATEGORI_PEMASUKAN)
    nominal = input_angka("Masukkan nominal pemasukan (Rp): ")
    keterangan = input("Keterangan [Enter untuk '-']: ").strip()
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
    print(
        "Pemasukan sebesar "
        + format_rupiah(nominal)
        + " ("
        + kategori
        + ") berhasil masuk ke Saldo Utama!"
    )


# ----------------------------------------------------------
# Fitur 3: Mencatat Transaksi Pengeluaran
# ----------------------------------------------------------
def catat_pengeluaran(saldo_awal, daftar_transaksi, daftar_target):
    print("\n--- 3. CATAT TRANSAKSI PENGELUARAN ---")
    saldo_utama = hitung_saldo_utama(saldo_awal, daftar_transaksi, daftar_target)
    total_target = hitung_total_tabungan_target(daftar_target)
    print("Saldo Utama (Tabungan Biasa) tersedia: " + format_rupiah(saldo_utama))

    tanggal = input_tanggal()
    kategori = pilih_kategori(KATEGORI_PENGELUARAN)
    nominal = input_angka("Masukkan nominal pengeluaran (Rp): ")

    # Percabangan cek kecukupan Saldo Utama
    if nominal > saldo_utama:
        print("Peringatan: Pengeluaran melebihi Saldo Utama (Tabungan Biasa)!")
        if total_target > 0:
            print(
                "Info: Anda memiliki "
                + format_rupiah(total_target)
                + " di Tabungan Target (bisa ditarik lewat Menu 4 jika darurat)."
            )
        lanjut = input("Tetap catat pengeluaran ini? (y/n): ").strip().lower()
        if lanjut != "y":
            print("Transaksi pengeluaran dibatalkan.")
            return

    keterangan = input("Keterangan [Enter untuk '-']: ").strip()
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
    print(
        "Pengeluaran sebesar "
        + format_rupiah(nominal)
        + " ("
        + kategori
        + ") berhasil dicatat dari Saldo Utama!"
    )


# ----------------------------------------------------------
# Fitur 6 & Kelola Tabungan Multi-Target (Menu 4)
# ----------------------------------------------------------
def tambah_target_tabungan(daftar_target):
    print("\n--- TAMBAH TARGET TABUNGAN BARU ---")
    nama = input("Nama tujuan tabungan (misal: Beli Laptop / Liburan): ").strip()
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
    print(
        "Target tabungan '"
        + nama
        + "' sebesar "
        + format_rupiah(nominal)
        + " berhasil dibuat!"
    )


def ubah_target_tabungan(daftar_target):
    print("\n--- UBAH NOMINAL TARGET TABUNGAN ---")
    indeks = pilih_target(daftar_target)
    if indeks == -1:
        return

    target = daftar_target[indeks]
    print(
        "Target saat ini untuk '"
        + target["nama"]
        + "': "
        + format_rupiah(target["target"])
    )
    nominal_baru = input_angka("Masukkan nominal target baru (Rp): ")
    target["target"] = nominal_baru
    print(
        "Target '"
        + target["nama"]
        + "' berhasil diubah menjadi "
        + format_rupiah(nominal_baru)
        + "."
    )


def setor_ke_target(saldo_awal, daftar_transaksi, daftar_target, riwayat_target):
    print("\n--- SETOR KE TABUNGAN TARGET ---")
    saldo_utama = hitung_saldo_utama(saldo_awal, daftar_transaksi, daftar_target)
    print("Saldo Utama (Tabungan Biasa) tersedia: " + format_rupiah(saldo_utama))

    if saldo_utama <= 0:
        print("Saldo Utama tidak cukup untuk disetor ke tabungan target.")
        return

    indeks = pilih_target(daftar_target)
    if indeks == -1:
        return

    target = daftar_target[indeks]
    sisa = target["target"] - target["terkumpul"]
    if sisa > 0:
        print("Sisa menuju target '" + target["nama"] + "': " + format_rupiah(sisa))
    else:
        print("Info: Target '" + target["nama"] + "' sudah tercapai sebelumnya.")

    tanggal = input_tanggal()
    nominal = input_angka("Masukkan nominal setor ke '" + target["nama"] + "' (Rp): ")

    if nominal > saldo_utama:
        print(
            "Gagal: Nominal setor melebihi Saldo Utama ("
            + format_rupiah(saldo_utama)
            + ")."
        )
        return

    keterangan = input("Keterangan [Enter untuk 'Setor target']: ").strip()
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
    bar = buat_progress_bar(persen)
    print(
        "Berhasil setor "
        + format_rupiah(nominal)
        + " dari Saldo Utama ke '"
        + target["nama"]
        + "'!"
    )
    print(
        "Progres '"
        + target["nama"]
        + "': "
        + format_rupiah(target["terkumpul"])
        + " / "
        + format_rupiah(target["target"])
        + " "
        + bar
        + " "
        + str(persen)
        + " %"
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

    print(
        "Dana tersedia di '"
        + target["nama"]
        + "': "
        + format_rupiah(target["terkumpul"])
    )
    print("Peringatan: Menarik dana ini akan mengurangi persentase pencapaian target.")
    konfirmasi = input("Lanjutkan penarikan ke Saldo Utama? (y/n): ").strip().lower()
    if konfirmasi != "y":
        print("Penarikan dibatalkan.")
        return

    tanggal = input_tanggal()
    nominal = input_angka("Masukkan nominal tarik ke Saldo Utama (Rp): ")

    if nominal > target["terkumpul"]:
        print(
            "Gagal: Nominal tarik melebihi dana target ("
            + format_rupiah(target["terkumpul"])
            + ")."
        )
        return

    keterangan = input("Keterangan [Enter untuk 'Tarik dana target']: ").strip()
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
    print(
        "Berhasil menarik "
        + format_rupiah(nominal)
        + " dari '"
        + target["nama"]
        + "' ke Saldo Utama."
    )
    print(
        "Sisa di '"
        + target["nama"]
        + "': "
        + format_rupiah(target["terkumpul"])
        + " ("
        + str(persen)
        + " %)"
    )


def hapus_target_tabungan(daftar_target, riwayat_target):
    print("\n--- HAPUS TARGET TABUNGAN ---")
    indeks = pilih_target(daftar_target)
    if indeks == -1:
        return

    target = daftar_target[indeks]
    if target["terkumpul"] > 0:
        print(
            "Info: Target '"
            + target["nama"]
            + "' masih memiliki dana "
            + format_rupiah(target["terkumpul"])
            + "."
        )
        print("Jika target dihapus, dana tersebut otomatis dikembalikan ke Saldo Utama.")

    konfirmasi = (
        input("Yakin ingin menghapus target '" + target["nama"] + "'? (y/n): ")
        .strip()
        .lower()
    )
    if konfirmasi != "y":
        print("Penghapusan target dibatalkan.")
        return

    if target["terkumpul"] > 0:
        riwayat_target.append(
            {
                "tanggal": "-",
                "aksi": "Tarik (Hapus Target)",
                "nama_target": target["nama"],
                "nominal": target["terkumpul"],
                "keterangan": "Dana dikembalikan ke Saldo Utama",
            }
        )

    daftar_target.pop(indeks)
    print("Target tabungan '" + target["nama"] + "' berhasil dihapus.")
    if target["terkumpul"] > 0:
        print(
            "Dana sebesar "
            + format_rupiah(target["terkumpul"])
            + " sudah dikembalikan ke Saldo Utama."
        )


def menu_kelola_target(saldo_awal, daftar_transaksi, daftar_target, riwayat_target):
    while True:
        saldo_utama = hitung_saldo_utama(saldo_awal, daftar_transaksi, daftar_target)
        total_target = hitung_total_tabungan_target(daftar_target)

        print("\n----------------------------------------------------------")
        print("  4. KELOLA TABUNGAN TARGET")
        print("----------------------------------------------------------")
        print("Saldo Utama (Biasa) : " + format_rupiah(saldo_utama))
        print(
            "Tabungan Target     : "
            + format_rupiah(total_target)
            + " ("
            + str(len(daftar_target))
            + " target)"
        )
        print("----------------------------------------------------------")
        print("1. Tambah Target Tabungan Baru")
        print("2. Ubah Nominal Target")
        print("3. Setor ke Tabungan Target (dari Saldo Utama)")
        print("4. Tarik dari Tabungan Target (ke Saldo Utama)")
        print("5. Hapus Target Tabungan")
        print("6. Lihat Daftar Semua Target & Progres")
        print("0. Kembali ke Menu Utama")

        pilihan = input("Pilih submenu (0-6): ").strip()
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
            hapus_target_tabungan(daftar_target, riwayat_target)
        elif pilihan == "6":
            print("\n  DAFTAR SEMUA TABUNGAN TARGET:")
            tampilkan_daftar_target(daftar_target)
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 0 sampai 6.")


# ----------------------------------------------------------
# Fitur 4: Pengelompokan Transaksi per Kategori
# ----------------------------------------------------------
def tampilkan_per_kategori(daftar_transaksi, tampilkan_judul=True, izinkan_rincian=False):
    if tampilkan_judul:
        print("\n==========================================================")
        print("    PENGELOMPOKAN TRANSAKSI BERDASARKAN KATEGORI")
        print("==========================================================")

    if len(daftar_transaksi) == 0:
        print("  Belum ada transaksi pemasukan atau pengeluaran.")
        return

    total_masuk = hitung_total_transaksi(daftar_transaksi, "Pemasukan")
    total_keluar = hitung_total_transaksi(daftar_transaksi, "Pengeluaran")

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
            porsi = round((total_kat / total_masuk) * 100, 1) if total_masuk > 0 else 0.0
            print(
                "   - "
                + kat
                + " : "
                + str(len(kel_masuk[kat]))
                + " transaksi | Total: "
                + format_rupiah(total_kat)
                + " ("
                + str(porsi)
                + " %)"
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
            porsi = (
                round((total_kat / total_keluar) * 100, 1) if total_keluar > 0 else 0.0
            )
            print(
                "   - "
                + kat
                + " : "
                + str(len(kel_keluar[kat]))
                + " transaksi | Total: "
                + format_rupiah(total_kat)
                + " ("
                + str(porsi)
                + " %)"
            )

    # Opsi lihat rincian transaksi di dalam tiap kategori
    if izinkan_rincian:
        lihat = (
            input("\n  Ingin melihat rincian transaksi di tiap kategori? (y/n): ")
            .strip()
            .lower()
        )
        if lihat == "y":
            if len(kel_masuk) > 0:
                print("\n  --- Rincian Kategori Pemasukan ---")
                for kat in kel_masuk:
                    print("  [" + kat + "]")
                    for item in kel_masuk[kat]:
                        print(
                            "    - ["
                            + item["tanggal"]
                            + "] +"
                            + format_rupiah(item["nominal"])
                            + " ("
                            + item["keterangan"]
                            + ")"
                        )
            if len(kel_keluar) > 0:
                print("\n  --- Rincian Kategori Pengeluaran ---")
                for kat in kel_keluar:
                    print("  [" + kat + "]")
                    for item in kel_keluar[kat]:
                        print(
                            "    - ["
                            + item["tanggal"]
                            + "] -"
                            + format_rupiah(item["nominal"])
                            + " ("
                            + item["keterangan"]
                            + ")"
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
        bar = buat_progress_bar(persen)
        status = tentukan_status_target(persen)
        print("   " + str(nomor) + ". " + item["nama"])
        print("      Target      : " + format_rupiah(item["target"]))
        print("      Terkumpul   : " + format_rupiah(item["terkumpul"]))
        if item["terkumpul"] < item["target"]:
            print(
                "      Sisa Target : "
                + format_rupiah(item["target"] - item["terkumpul"])
            )
        else:
            print(
                "      Kelebihan   : "
                + format_rupiah(item["terkumpul"] - item["target"])
            )
        print("      Pencapaian  : " + bar + " " + str(persen) + " %")
        print("      Status      : " + status)
        nomor = nomor + 1

    # Total gabungan seluruh target
    total_terkumpul = hitung_total_tabungan_target(daftar_target)
    total_target = hitung_total_nominal_target(daftar_target)
    persen_total = hitung_persentase_target(total_terkumpul, total_target)
    bar_total = buat_progress_bar(persen_total)
    print("   ------------------------------------------------------")
    print(
        "   Total Semua Target: "
        + format_rupiah(total_terkumpul)
        + " / "
        + format_rupiah(total_target)
    )
    print("   Progres Gabungan  : " + bar_total + " " + str(persen_total) + " %")


def tampilkan_rincian_saldo_dan_target(saldo_awal, daftar_transaksi, daftar_target):
    saldo_utama = hitung_saldo_utama(saldo_awal, daftar_transaksi, daftar_target)
    total_target = hitung_total_tabungan_target(daftar_target)
    saldo_akhir = hitung_saldo_akhir(saldo_awal, daftar_transaksi)

    print("\n==========================================================")
    print("     RINCIAN SALDO & PENCAPAIAN TARGET TABUNGAN")
    print("==========================================================")
    print("  Saldo Utama (Tabungan Biasa) : " + format_rupiah(saldo_utama))
    print(
        "  Total Tabungan Target        : "
        + format_rupiah(total_target)
        + " ("
        + str(len(daftar_target))
        + " target)"
    )
    print("  ------------------------------------------------------")
    print("  TOTAL SALDO AKHIR            : " + format_rupiah(saldo_akhir))

    print("\n  PROGRES MASING-MASING TABUNGAN TARGET:")
    tampilkan_daftar_target(daftar_target)
    print("==========================================================")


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
    kat_terbesar, nom_terbesar = cari_pengeluaran_terbesar(daftar_transaksi)

    print("\n==========================================================")
    print("    LAPORAN KEUANGAN & PERKEMBANGAN TABUNGAN PRIBADI")
    print("                       KELOMPOK 3")
    print("==========================================================")

    # Bagian 1: Daftar Transaksi
    print("\n1. DAFTAR TRANSAKSI (PEMASUKAN & PENGELUARAN):")
    if len(daftar_transaksi) == 0:
        print("   Belum ada transaksi.")
    else:
        nomor = 1
        for t in daftar_transaksi:
            tanda = "+" if t["jenis"] == "Pemasukan" else "-"
            print(
                "   "
                + str(nomor)
                + ". ["
                + t["tanggal"]
                + "] "
                + t["jenis"]
                + " - "
                + t["kategori"]
                + " : "
                + tanda
                + format_rupiah(t["nominal"])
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
                + " : "
                + format_rupiah(r["nominal"])
                + " ("
                + r["keterangan"]
                + ")"
            )
            nomor = nomor + 1

    # Bagian 4: Ringkasan Keuangan, Analisa Singkat, & Rincian 2 Pos Saldo
    print("\n4. RINGKASAN & ANALISA KEUANGAN:")
    print("   Saldo Awal                     : " + format_rupiah(saldo_awal))
    print("   Total Pemasukan                : " + format_rupiah(total_pemasukan))
    print("   Total Pengeluaran              : " + format_rupiah(total_pengeluaran))
    print("   Selisih Arus Kas               : " + format_rupiah(selisih))

    if selisih > 0:
        print("   Kondisi Keuangan               : Surplus (Pemasukan lebih besar)")
    elif selisih < 0:
        print("   Kondisi Keuangan               : Defisit (Pengeluaran lebih besar)")
    else:
        print("   Kondisi Keuangan               : Seimbang")

    if total_pemasukan > 0:
        rasio = round((total_pengeluaran / total_pemasukan) * 100, 1)
        print("   Rasio Pengeluaran              : " + str(rasio) + " % dari pemasukan")

    if kat_terbesar != "" and total_pengeluaran > 0:
        porsi_besar = round((nom_terbesar / total_pengeluaran) * 100, 1)
        print(
            "   Pengeluaran Terbesar           : "
            + kat_terbesar
            + " ("
            + format_rupiah(nom_terbesar)
            + " / "
            + str(porsi_besar)
            + " %)"
        )

    print("   ------------------------------------------------------")
    print("   Rincian Posisi Uang Saat Ini:")
    print("   - Saldo Utama (Tabungan Biasa) : " + format_rupiah(saldo_utama))
    print(
        "   - Tabungan Target ("
        + str(len(daftar_target))
        + " target)   : "
        + format_rupiah(total_target)
    )
    print("   ------------------------------------------------------")
    print("   TOTAL SALDO AKHIR              : " + format_rupiah(saldo_akhir))

    # Bagian 5: Perkembangan Tabungan Target
    print("\n5. PERKEMBANGAN TABUNGAN TARGET:")
    tampilkan_daftar_target(daftar_target)
    print("==========================================================")


# ----------------------------------------------------------
# Menu 8: Hapus Transaksi yang Salah Input
# ----------------------------------------------------------
def hapus_transaksi(saldo_awal, daftar_transaksi, daftar_target):
    print("\n--- 8. HAPUS TRANSAKSI ---")
    if len(daftar_transaksi) == 0:
        print("Belum ada transaksi yang bisa dihapus.")
        return

    nomor = 1
    for t in daftar_transaksi:
        print(
            "  "
            + str(nomor)
            + ". ["
            + t["tanggal"]
            + "] "
            + t["jenis"]
            + " - "
            + t["kategori"]
            + " : "
            + format_rupiah(t["nominal"])
            + " ("
            + t["keterangan"]
            + ")"
        )
        nomor = nomor + 1

    while True:
        pilihan = input("Pilih nomor transaksi yang ingin dihapus (0 untuk batal): ").strip()
        if pilihan == "0":
            print("Penghapusan transaksi dibatalkan.")
            return
        if pilihan.isdigit():
            indeks = int(pilihan)
            if indeks >= 1 and indeks <= len(daftar_transaksi):
                trx = daftar_transaksi[indeks - 1]
                # Cek jika menghapus pemasukan membuat Saldo Utama minus
                if trx["jenis"] == "Pemasukan":
                    saldo_utama = hitung_saldo_utama(
                        saldo_awal, daftar_transaksi, daftar_target
                    )
                    if saldo_utama - trx["nominal"] < 0:
                        print(
                            "Peringatan: Menghapus pemasukan ini akan membuat Saldo Utama minus ("
                            + format_rupiah(saldo_utama - trx["nominal"])
                            + ")."
                        )

                konfirmasi = (
                    input(
                        "Yakin hapus transaksi "
                        + trx["jenis"]
                        + " "
                        + format_rupiah(trx["nominal"])
                        + "? (y/n): "
                    )
                    .strip()
                    .lower()
                )
                if konfirmasi == "y":
                    daftar_transaksi.pop(indeks - 1)
                    print("Transaksi berhasil dihapus!")
                else:
                    print("Penghapusan transaksi dibatalkan.")
                return
        print("Nomor transaksi tidak valid, coba lagi.")


# ----------------------------------------------------------
# Menu 9: Muat Data Contoh untuk Simulasi / Demo Presentasi
# ----------------------------------------------------------
def muat_data_contoh(daftar_transaksi, daftar_target, riwayat_target):
    print("\n--- 9. MUAT DATA CONTOH (DEMO PRESENTASI) ---")
    if len(daftar_transaksi) > 0 or len(daftar_target) > 0:
        konfirmasi = (
            input("Data saat ini sudah terisi. Timpa dengan data contoh? (y/n): ")
            .strip()
            .lower()
        )
        if konfirmasi != "y":
            print("Muat data contoh dibatalkan.")
            return None

    daftar_transaksi.clear()
    daftar_target.clear()
    riwayat_target.clear()

    saldo_awal_contoh = 1000000

    contoh_transaksi = [
        ("01-12-2026", "Pemasukan", "Gaji", 3500000, "Gaji bulanan"),
        ("03-12-2026", "Pengeluaran", "Makanan", 350000, "Belanja bahan makanan"),
        ("05-12-2026", "Pengeluaran", "Transportasi", 150000, "Bensin & ojek online"),
        ("10-12-2026", "Pemasukan", "Usaha", 750000, "Jasa desain grafis"),
        ("12-12-2026", "Pengeluaran", "Tagihan", 400000, "Listrik & internet"),
        ("18-12-2026", "Pengeluaran", "Makanan", 200000, "Makan bersama teman"),
        ("22-12-2026", "Pengeluaran", "Pendidikan", 250000, "Beli buku & kursus"),
        ("25-12-2026", "Pemasukan", "Bonus", 500000, "Bonus akhir tahun"),
    ]

    for item in contoh_transaksi:
        daftar_transaksi.append(
            {
                "tanggal": item[0],
                "jenis": item[1],
                "kategori": item[2],
                "nominal": item[3],
                "keterangan": item[4],
            }
        )

    daftar_target.append(
        {"nama": "Beli Laptop", "target": 5000000, "terkumpul": 1800000}
    )
    daftar_target.append(
        {"nama": "Dana Darurat", "target": 2000000, "terkumpul": 1200000}
    )

    riwayat_target.append(
        {
            "tanggal": "02-12-2026",
            "aksi": "Setor",
            "nama_target": "Beli Laptop",
            "nominal": 1800000,
            "keterangan": "Sisihkan dari gaji",
        }
    )
    riwayat_target.append(
        {
            "tanggal": "15-12-2026",
            "aksi": "Setor",
            "nama_target": "Dana Darurat",
            "nominal": 1200000,
            "keterangan": "Tabungan cadangan bulanan",
        }
    )

    print("Data contoh berhasil dimuat!")
    print("Silakan pilih Menu 7 untuk langsung melihat Laporan Keuangan Lengkap.")
    return saldo_awal_contoh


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

        print("\n==========================================================")
        print("    PENGELOLAAN KEUANGAN & TABUNGAN - KELOMPOK 3")
        print("==========================================================")
        print("Saldo Utama (Biasa) : " + format_rupiah(saldo_utama))
        print(
            "Tabungan Target     : "
            + format_rupiah(total_target)
            + " ("
            + str(len(daftar_target))
            + " target)"
        )
        print("Total Saldo Akhir   : " + format_rupiah(saldo_akhir))
        print("----------------------------------------------------------")
        print("1. Input / Ubah Saldo Awal")
        print("2. Catat Transaksi Pemasukan")
        print("3. Catat Transaksi Pengeluaran")
        print("4. Kelola Tabungan Target (Buat/Ubah/Hapus/Setor/Tarik)")
        print("5. Lihat Pengelompokan Transaksi per Kategori")
        print("6. Cek Rincian Saldo & Pencapaian Target Tabungan")
        print("7. Tampilkan Laporan Keuangan Lengkap")
        print("8. Hapus Transaksi")
        print("9. Muat Data Contoh (Demo Presentasi)")
        print("0. Keluar")
        print("----------------------------------------------------------")

        pilihan = input("Pilih menu (0-9): ").strip()

        if pilihan == "1":
            saldo_awal = input_saldo_awal(saldo_awal, daftar_transaksi, daftar_target)
            jeda()
        elif pilihan == "2":
            catat_pemasukan(daftar_transaksi)
            jeda()
        elif pilihan == "3":
            catat_pengeluaran(saldo_awal, daftar_transaksi, daftar_target)
            jeda()
        elif pilihan == "4":
            menu_kelola_target(
                saldo_awal, daftar_transaksi, daftar_target, riwayat_target
            )
        elif pilihan == "5":
            tampilkan_per_kategori(daftar_transaksi, izinkan_rincian=True)
            jeda()
        elif pilihan == "6":
            tampilkan_rincian_saldo_dan_target(
                saldo_awal, daftar_transaksi, daftar_target
            )
            jeda()
        elif pilihan == "7":
            tampilkan_laporan_lengkap(
                saldo_awal, daftar_transaksi, daftar_target, riwayat_target
            )
            jeda()
        elif pilihan == "8":
            hapus_transaksi(saldo_awal, daftar_transaksi, daftar_target)
            jeda()
        elif pilihan == "9":
            hasil = muat_data_contoh(daftar_transaksi, daftar_target, riwayat_target)
            if hasil is not None:
                saldo_awal = hasil
            jeda()
        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan program ini!")
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 0 sampai 9.")


if __name__ == "__main__":
    main()
