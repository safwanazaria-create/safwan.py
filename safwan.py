class TeknisiListrik:
    def __init__(self, nama):
        self.nama = nama
        self.pekerjaan = []

    def hitung_arus(self, tegangan, hambatan):
        # Hukum Ohm: I = V / R
        arus = tegangan / hambatan
        return arus

    def hitung_daya(self, tegangan, arus):
        # Rumus daya: P = V * I
        daya = tegangan * arus
        return daya

    def tambah_pekerjaan(self, deskripsi):
        self.pekerjaan.append(deskripsi)

    def tampilkan_pekerjaan(self):
        print("\nDaftar pekerjaan teknisi:")
        for i, kerja in enumerate(self.pekerjaan, start=1):
            print(f"{i}. {kerja}")


# ===== Program Utama =====
nama = input("Masukkan nama teknisi: ")
teknisi = TeknisiListrik(nama)

print(f"\nHalo, {teknisi.nama} 👷‍♂️⚡")

while True:
    print("\nMenu:")
    print("1. Hitung Arus Listrik")
    print("2. Hitung Daya Listrik")
    print("3. Tambah Pekerjaan")
    print("4. Lihat Daftar Pekerjaan")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        V = float(input("Masukkan tegangan (Volt): "))
        R = float(input("Masukkan hambatan (Ohm): "))
        I = teknisi.hitung_arus(V, R)
        print(f"Arus listrik = {I:.2f} Ampere")

    elif pilihan == "2":
        V = float(input("Masukkan tegangan (Volt): "))
        I = float(input("Masukkan arus (Ampere): "))
        P = teknisi.hitung_daya(V, I)
        print(f"Daya listrik = {P:.2f} Watt")

    elif pilihan == "3":
        kerja = input("Masukkan deskripsi pekerjaan: ")
        teknisi.tambah_pekerjaan(kerja)
        print("Pekerjaan berhasil ditambahkan ✔️")

    elif pilihan == "4":
        teknisi.tampilkan_pekerjaan()

    elif pilihan == "5":
        print("Program selesai. Tetap aman bekerja ⚡")
        break

    else:
        print("Pilihan tidak valid!")
