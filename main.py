"""
Tugas Besar Pemrograman Dasar - Prodi Teknik Informatika Polindra
Studi Kasus : Penjualan Tiket Bus Antar-Kota ( 09 )
Kelompok : 05
Anggota : 1. Alisya Putri - 2603002
          2. Nursanti Lutfianah - 2603019
"""

NAMA_FILE = "data_tiket_bus.txt"
KAPASITAS_KURSI = 20
KURSI_PER_BARIS = 4
TARIF_RUTE = {
    "Indramayu - Cirebon": 35000,
    "Indramayu - Bandung": 70000,
    "Indramayu - Jakarta": 85000,
    "Indramayu - Semarang": 120000,
}
DAFTAR_JADWAL = ["06:00", "09:00", "13:00", "19:00"]
DAFTAR_MENU = ["1. Tampilkan Semua Pemesanan", "2. Tambah Pemesanan",
               "3. Cari Pemesanan", "4. Ubah Pemesanan", "5. Batalkan Pemesanan",
               "6. Laporan Pendapatan per Rute", "7. Denah Kursi", "0. Keluar"]

# BAGIAN 1: PENYIMPANAN BERKAS (BACA & TULIS DATA)
def muat_data(nama_file: str) -> list:
    """Membaca data tiket dari berkas teks ke dalam list of dictionary.
    Args: nama_file (str): Nama atau jalur berkas teks sumber data
    Returns: list: Kumpulan tiket dalam bentuk list berisi dictionary.
    """
    daftar_data = []
    try:
        with open(nama_file, mode="r", encoding="utf-8") as file:
            for nomor, baris in enumerate(file, start=1):
                baris = baris.strip()
                if not baris:
                    continue
                try:
                    bagian = baris.split("|")
                    item = {
                        "kode": bagian[0],
                        "nama": bagian[1],
                        "rute": bagian[2],
                        "jadwal": bagian[3],
                        "kursi": int(bagian[4]),
                        "harga": int(bagian[5]),
                    }
                    if not data_valid(item, daftar_data):
                        raise ValueError("data tidak logis")
                    daftar_data.append(item)
                except (ValueError, IndexError):
                    print(f"[Peringatan] Baris {nomor} dilewati: format tidak valid.")
    except FileNotFoundError:
        try:
            with open(nama_file, mode="w", encoding="utf-8"):
                pass
        except OSError:
            print("[Peringatan] Berkas data tidak dapat dibuat.")
    except UnicodeDecodeError:
        print("[Peringatan] Berkas rusak, sebagian data tidak terbaca.")
    return daftar_data

def simpan_data(nama_file: str, daftar_data: list) -> bool:
    """Menyimpan seluruh tiket ke dalam berkas teks.
    Args: nama_file (str): Nama atau jalur berkas tujuan; daftar_data (list): Kumpulan tiket yang akan disimpan
    Returns: bool: True jika berhasil disimpan, False jika gagal menulis berkas.
    """
    try:
        with open(nama_file, mode="w", encoding="utf-8") as file:
            for t in daftar_data:
                file.write(f"{t['kode']}|{t['nama']}|{t['rute']}|{t['jadwal']}"
                           f"|{t['kursi']}|{t['harga']}\n")
        return True
    except OSError:
        return False

# BAGIAN 2: LOGIKA PENGOLAHAN & PERHITUNGAN (TANPA input() DAN print())
def teks_valid(teks: str) -> bool:
    """Memeriksa apakah teks tidak kosong dan tidak memuat pemisah '|'.
    Args: teks (str): Teks yang akan diperiksa
    Returns: bool: True jika teks valid, False jika tidak.
    """
    return bool(teks.strip()) and "|" not in teks

def kursi_terisi(daftar_data: list, rute: str, jadwal: str,
                 abaikan_kode: str = "") -> list:
    """Mengumpulkan nomor kursi yang sudah dipesan pada rute dan jadwal tertentu.
    Args: daftar_data (list): Kumpulan tiket; rute (str): Nama rute perjalanan; jadwal (str): Jam keberangkatan; abaikan_kode (str): Kode booking yang dikecualikan (untuk proses ubah)
    Returns: list: Daftar nomor kursi (int) yang sudah terisi.
    """
    return [t["kursi"] for t in daftar_data
            if t["rute"] == rute and t["jadwal"] == jadwal
            and t["kode"].lower() != abaikan_kode.lower()]

def data_valid(item: dict, daftar_data: list) -> bool:
    """Memeriksa kelayakan satu rekaman tiket saat dimuat dari berkas.
    Args: item (dict): Rekaman tiket yang diperiksa; daftar_data (list): Tiket yang sudah dimuat sebelumnya
    Returns: bool: True jika rekaman logis dan tidak bentrok, False jika tidak.
    """
    if not teks_valid(item["kode"]) or not teks_valid(item["nama"]):
        return False
    if item["rute"] not in TARIF_RUTE or item["jadwal"] not in DAFTAR_JADWAL:
        return False
    if not 1 <= item["kursi"] <= KAPASITAS_KURSI or item["harga"] <= 0:
        return False
    if item["kursi"] in kursi_terisi(daftar_data, item["rute"], item["jadwal"]):
        return False
    return cari_indeks_by_kode(daftar_data, item["kode"]) == -1

def cari_indeks_by_kode(daftar_data: list, kode_cari: str) -> int:
    """Mencari posisi indeks tiket berdasarkan kode booking.
    Args: daftar_data (list): Kumpulan tiket yang dicari; kode_cari (str): Kode booking yang ingin ditemukan
    Returns: int: Indeks data jika ditemukan, atau -1 jika tidak ditemukan.
    """
    for indeks, item in enumerate(daftar_data):
        if item["kode"].lower() == kode_cari.lower():
            return indeks
    return -1

def cari_berdasarkan_nama(daftar_data: list, kata_kunci: str) -> list:
    """Mencari tiket yang nama penumpangnya memuat kata kunci.
    Args: daftar_data (list): Kumpulan tiket yang dicari; kata_kunci (str): Potongan nama penumpang (tidak peka huruf besar)
    Returns: list: Daftar tiket (dictionary) yang cocok.
    """
    return [t for t in daftar_data if kata_kunci.lower() in t["nama"].lower()]

def buat_kode_booking(daftar_data: list) -> str:
    """Membuat kode booking baru berformat BK001, BK002, dan seterusnya.
    Args: daftar_data (list): Kumpulan tiket yang sudah ada
    Returns: str: Kode booking unik yang belum dipakai.
    """
    nomor = len(daftar_data) + 1
    while cari_indeks_by_kode(daftar_data, f"BK{nomor:03d}") != -1:
        nomor += 1
    return f"BK{nomor:03d}"

def hitung_statistik_rute(daftar_data: list) -> dict:
    """Menghitung jumlah penumpang dan pendapatan untuk setiap rute.
    Args: daftar_data (list): Kumpulan tiket yang akan dihitung
    Returns: dict: Kunci nama rute, nilai dictionary berisi 'penumpang' dan 'pendapatan'.
    """
    hasil = {rute: {"penumpang": 0, "pendapatan": 0} for rute in TARIF_RUTE}
    for t in daftar_data:
        hasil[t["rute"]]["penumpang"] += 1
        hasil[t["rute"]]["pendapatan"] += t["harga"]
    return hasil

def buat_denah(daftar_data: list, rute: str, jadwal: str) -> list:
    """Menyusun denah kursi bus dalam bentuk baris teks.
    Args: daftar_data (list): Kumpulan tiket; rute (str): Nama rute perjalanan; jadwal (str): Jam keberangkatan
    Returns: list: Daftar string, satu string per baris denah. [XX] berarti terisi.
    """
    terisi = kursi_terisi(daftar_data, rute, jadwal)
    baris_denah = ["[ SOPIR ]".center(22), ""]
    for awal in range(1, KAPASITAS_KURSI + 1, KURSI_PER_BARIS):
        sel = ["[XX]" if no in terisi else f"[{no:02d}]"
               for no in range(awal, awal + KURSI_PER_BARIS)]
        baris_denah.append(f"{sel[0]} {sel[1]}    {sel[2]} {sel[3]}")
    return baris_denah

# BAGIAN 3: VALIDASI MASUKAN & ANTARMUKA PENGGUNA (CLI)
def input_angka_valid(pesan: str, minimal: int = 0, maksimal: int = None) -> int:
    """Meminta bilangan bulat dari pengguna sampai masukannya valid.
    Args: pesan (str): Teks prompt yang ditampilkan kepada pengguna; minimal (int): Batas nilai minimum yang diperbolehkan; maksimal (int): Batas nilai maksimum (None jika tanpa batas)
    Returns: int: Bilangan bulat valid dalam rentang yang diminta.
    """
    while True:
        try:
            angka = int(input(pesan))
            if angka < minimal:
                print(f"[Galat] Nilai tidak boleh kurang dari {minimal}.")
            elif maksimal is not None and angka > maksimal:
                print(f"[Galat] Nilai tidak boleh lebih dari {maksimal}.")
            else:
                return angka
        except ValueError:
            print("[Galat] Masukan harus berupa bilangan bulat!")

def input_teks_valid(pesan: str) -> str:
    """Meminta teks tidak kosong dan tanpa karakter '|' dari pengguna.
    Args: pesan (str): Teks prompt yang ditampilkan kepada pengguna
    Returns: str: Teks valid yang sudah dibersihkan spasi di tepinya.
    """
    while True:
        teks = input(pesan)
        if teks_valid(teks):
            return teks.strip()
        print("[Galat] Teks tidak boleh kosong dan tidak boleh memuat '|'.")

def pilih_rute() -> str:
    """Menampilkan daftar rute dan meminta pengguna memilih satu.
    Returns: str: Nama rute yang dipilih.
    """
    daftar = list(TARIF_RUTE.items())
    print("\nPilih Rute:")
    for no, (rute, tarif) in enumerate(daftar, start=1):
        print(f"  {no}. {rute:<22} Rp{tarif:>9,}")
    return daftar[input_angka_valid("Nomor rute: ", 1, len(daftar)) - 1][0]

def pilih_jadwal() -> str:
    """Menampilkan daftar jam keberangkatan dan meminta pengguna memilih satu.
    Returns: str: Jam keberangkatan yang dipilih.
    """
    print("\nPilih Jadwal:")
    for no, jam in enumerate(DAFTAR_JADWAL, start=1):
        print(f"  {no}. {jam}")
    return DAFTAR_JADWAL[input_angka_valid("Nomor jadwal: ", 1, len(DAFTAR_JADWAL)) - 1]

def tampilkan_denah(daftar_data: list, rute: str, jadwal: str) -> None:
    """Mencetak denah kursi beserta jumlah kursi kosong.
    Args: daftar_data (list): Kumpulan tiket; rute (str): Nama rute perjalanan; jadwal (str): Jam keberangkatan
    """
    sisa = KAPASITAS_KURSI - len(kursi_terisi(daftar_data, rute, jadwal))
    print(f"\nDENAH KURSI | {rute} | {jadwal} | Sisa: {sisa}/{KAPASITAS_KURSI}")
    for baris in buat_denah(daftar_data, rute, jadwal):
        print(baris)

def pilih_kursi(daftar_data: list, rute: str, jadwal: str, abaikan_kode: str = ""):
    """Menampilkan denah lalu meminta nomor kursi yang masih kosong.
    Args: daftar_data (list): Kumpulan tiket; rute (str): Nama rute perjalanan; jadwal (str): Jam keberangkatan; abaikan_kode (str): Kode booking yang dikecualikan saat mengubah kursi
    Returns: int: Nomor kursi yang dipilih, atau None jika kursi sudah penuh.
    """
    tampilkan_denah(daftar_data, rute, jadwal)
    terisi = kursi_terisi(daftar_data, rute, jadwal, abaikan_kode)
    if len(terisi) >= KAPASITAS_KURSI:
        print("[Galat] Semua kursi pada jadwal ini sudah penuh.")
        return None
    while True:
        kursi = input_angka_valid("Nomor kursi: ", 1, KAPASITAS_KURSI)
        if kursi in terisi:
            print("[Galat] Kursi sudah dipesan, pilih kursi lain.")
        else:
            return kursi

def tampilkan_tabel(daftar_data: list) -> None:
    """Menampilkan seluruh tiket ke layar dalam format tabel rapi.
    Args: daftar_data (list): Kumpulan tiket yang akan ditampilkan
    """
    print("\n" + "=" * 84)
    print(f"{'KODE':<7} | {'NAMA PENUMPANG':<20} | {'RUTE':<22} | "
          f"{'JAM':<5} | {'KURSI':>5} | {'HARGA':>10}")
    print("=" * 84)
    if not daftar_data:
        print(f"{'Belum ada data tersimpan.':^84}")
    else:
        for t in daftar_data:
            print(f"{t['kode']:<7} | {t['nama']:<20.20} | {t['rute']:<22} | "
                  f"{t['jadwal']:<5} | {t['kursi']:>5} | {t['harga']:>10,}")
    print("=" * 84)

def menu_tambah(data: list) -> None:
    """Menambah satu pemesanan tiket baru lalu menyimpannya ke berkas.
    Args: data (list): Kumpulan tiket yang akan ditambah
    """
    print("\n--- TAMBAH PEMESANAN ---")
    nama = input_teks_valid("Nama penumpang: ")
    rute = pilih_rute()
    jadwal = pilih_jadwal()
    kursi = pilih_kursi(data, rute, jadwal)
    if kursi is None:
        return
    tiket = {"kode": buat_kode_booking(data), "nama": nama, "rute": rute,
             "jadwal": jadwal, "kursi": kursi, "harga": TARIF_RUTE[rute]}
    data.append(tiket)
    if simpan_data(NAMA_FILE, data):
        print(f"[Sukses] Booking {tiket['kode']} tersimpan. Total Rp{tiket['harga']:,}")
    else:
        print("[Galat] Data tercatat di memori, tetapi gagal ditulis ke berkas.")

def menu_cari(data: list) -> None:
    """Mencari tiket berdasarkan kode booking atau nama penumpang.
    Args: data (list): Kumpulan tiket yang dicari
    """
    print("\n--- CARI PEMESANAN ---\n1. Berdasarkan kode booking\n2. Berdasarkan nama")
    if input_angka_valid("Pilih (1-2): ", 1, 2) == 1:
        indeks = cari_indeks_by_kode(data, input_teks_valid("Kode booking: "))
        hasil = [data[indeks]] if indeks != -1 else []
    else:
        hasil = cari_berdasarkan_nama(data, input_teks_valid("Kata kunci nama: "))
    if hasil:
        tampilkan_tabel(hasil)
    else:
        print("[Info] Data tidak ditemukan.")

def menu_ubah(data: list) -> None:
    """Mengubah nama penumpang atau jadwal dan kursi dari satu tiket.
    Args: data (list): Kumpulan tiket yang akan diubah
    """
    print("\n--- UBAH PEMESANAN ---")
    indeks = cari_indeks_by_kode(data, input_teks_valid("Kode booking: "))
    if indeks == -1:
        print("[Info] Kode booking tidak ditemukan.")
        return
    tiket = data[indeks]
    tampilkan_tabel([tiket])
    print("1. Ubah nama penumpang\n2. Ubah jadwal dan kursi")
    if input_angka_valid("Pilih (1-2): ", 1, 2) == 1:
        tiket["nama"] = input_teks_valid("Nama baru: ")
    else:
        jadwal = pilih_jadwal()
        kursi = pilih_kursi(data, tiket["rute"], jadwal, tiket["kode"])
        if kursi is None:
            return
        tiket["jadwal"], tiket["kursi"] = jadwal, kursi
    if simpan_data(NAMA_FILE, data):
        print("[Sukses] Data berhasil diubah.")
    else:
        print("[Galat] Perubahan gagal ditulis ke berkas.")

def menu_hapus(data: list) -> None:
    """Membatalkan (menghapus) satu tiket setelah konfirmasi pengguna.
    Args: data (list): Kumpulan tiket yang akan dihapus salah satunya
    """
    print("\n--- BATALKAN PEMESANAN ---")
    indeks = cari_indeks_by_kode(data, input_teks_valid("Kode booking: "))
    if indeks == -1:
        print("[Info] Kode booking tidak ditemukan.")
        return
    tampilkan_tabel([data[indeks]])
    if input("Yakin hapus? (y/n): ").strip().lower() != "y":
        print("[Info] Penghapusan dibatalkan.")
        return
    data.pop(indeks)
    if simpan_data(NAMA_FILE, data):
        print("[Sukses] Pemesanan dibatalkan.")
    else:
        print("[Galat] Perubahan gagal ditulis ke berkas.")

def menu_laporan(data: list) -> None:
    """Menampilkan laporan penumpang dan pendapatan per rute beserta peringkatnya.
    Args: data (list): Kumpulan tiket yang direkap
    """
    statistik = hitung_statistik_rute(data)
    total = sum(s["pendapatan"] for s in statistik.values())
    peringkat = sorted(statistik.items(), key=lambda x: x[1]["pendapatan"], reverse=True)
    print("\n" + "=" * 70)
    print(f"{'#':<3} | {'RUTE':<22} | {'PENUMPANG':>9} | {'PENDAPATAN':>13} | {'%':>6}")
    print("=" * 70)
    for no, (rute, s) in enumerate(peringkat, start=1):
        persen = s["pendapatan"] / total * 100 if total else 0.0
        print(f"{no:<3} | {rute:<22} | {s['penumpang']:>9} | "
              f"{s['pendapatan']:>13,} | {persen:>5.1f}%")
    print("=" * 70)
    print(f"Total penumpang : {len(data)}\nTotal pendapatan: Rp{total:,}")
    if total:
        print(f"Rute terlaris   : {peringkat[0][0]}")

def main() -> None:
    """Fungsi utama untuk menjalankan siklus menu aplikasi konsol."""
    data = muat_data(NAMA_FILE)
    try:
        while True:
            print("\n--- MENU UTAMA: TIKET BUS ANTAR-KOTA ---")
            for baris_menu in DAFTAR_MENU:
                print(baris_menu)
            pilihan = input("Pilih menu (0-7): ").strip()
            if pilihan == "1":
                tampilkan_tabel(data)
            elif pilihan == "2":
                menu_tambah(data)
            elif pilihan == "3":
                menu_cari(data)
            elif pilihan == "4":
                menu_ubah(data)
            elif pilihan == "5":
                menu_hapus(data)
            elif pilihan == "6":
                menu_laporan(data)
            elif pilihan == "7":
                print("\n--- DENAH KURSI ---")
                tampilkan_denah(data, pilih_rute(), pilih_jadwal())
            elif pilihan == "0":
                break
            else:
                print("[Galat] Pilihan menu tidak tersedia. Silakan coba lagi.")
    except (KeyboardInterrupt, EOFError):
        print("\n[Info] Program dihentikan oleh pengguna.")
    simpan_data(NAMA_FILE, data)
    print("Data berhasil disimpan. Program selesai.")

if __name__ == "__main__":
    main()