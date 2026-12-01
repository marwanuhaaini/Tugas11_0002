from modul_ulasan import (
    input_ulasan,
    analisis_sentimen,
    word_frequency,
    cek_keunikan
)


# Program Utama
def menu_utama():
    while True:
        print("\n====================================")
        print("   SISTEM ANALISIS ULASAN GOJEK")
        print("        PT GoTo Gojek Tokopedia")
        print("====================================")
        print("1. Input dan Validasi Ulasan")
        print("2. Analisis Sentimen")
        print("3. Kata Paling Sering Muncul")
        print("4. Cek Keunikan Kata")
        print("5. Keluar")
        print("====================================")

        pilihan = input("Pilih menu (1-5): ")

        try:
            if pilihan == "1":
                input_ulasan()

            elif pilihan == "2":
                analisis_sentimen()

            elif pilihan == "3":
                word_frequency()

            elif pilihan == "4":
                cek_keunikan()

            elif pilihan == "5":
                print("\nTerima kasih telah menggunakan program!")
                print("Program selesai.")
                break

            else:
                print("Pilihan tidak tersedia!")

        except (ValueError, TypeError) as e:
            print("Terjadi kesalahan:", e)


if __name__ == "__main__":
    menu_utama()