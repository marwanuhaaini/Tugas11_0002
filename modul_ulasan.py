from data_ulasan import daftar_ulasan
from data_ulasan import kata_positif, kata_negatif


# Fitur 1: Input dan Validasi Ulasan
def input_ulasan():
    print("\n--- INPUT ULASAN APLIKASI GOJEK ---")

    ulasan = input("Masukkan ulasan: ")

    ulasan = ulasan.strip().lower()

    ulasan = ulasan.replace("!", "")
    ulasan = ulasan.replace("?", "")
    ulasan = ulasan.replace(".", "")
    ulasan = ulasan.replace(",", "")

    if ulasan == "":
        print("Error: Ulasan tidak boleh kosong!")
    else:
        daftar_ulasan.append(ulasan)
        print("Ulasan berhasil disimpan!")


# Fitur 2: Analisis Sentimen
def analisis_sentimen():
    if len(daftar_ulasan) == 0:
        print("Belum ada ulasan yang tersimpan.")
        return

    print("\n--- HASIL ANALISIS SENTIMEN ---")

    for ulasan in daftar_ulasan:
        skor_positif = 0
        skor_negatif = 0

        daftar_kata = ulasan.split()

        for kata in daftar_kata:
            if kata in kata_positif:
                skor_positif += 1

            elif kata in kata_negatif:
                skor_negatif += 1

        print("\nUlasan:", ulasan)

        if skor_positif > skor_negatif:
            print("Ulasan cenderung POSITIF")

        else:
            print("Ulasan cenderung NEGATIF")


# Fitur 3: Kata Paling Sering Muncul
def word_frequency():
    if len(daftar_ulasan) == 0:
        print("Belum ada ulasan yang tersimpan.")
        return

    print("\n--- WORD FREQUENCY ---")

    gabungan = " ".join(daftar_ulasan)

    daftar_kata = gabungan.split()

    frekuensi = {}

    for kata in daftar_kata:
        if kata in frekuensi:
            frekuensi[kata] += 1

        else:
            frekuensi[kata] = 1

    hasil = sorted(
        frekuensi.items(),
        key=lambda x: x[1],
        reverse=True
    )

    print("Top 3 Kata Paling Sering Muncul:")

    for kata, jumlah in hasil[:3]:
        print(kata, ":", jumlah, "kali")


# Fitur 4: Cek Keunikan Kata
def cek_keunikan():
    if len(daftar_ulasan) == 0:
        print("Belum ada ulasan yang tersimpan.")
        return

    print("\n--- CEK KEUNIKAN KATA ---")

    gabungan = " ".join(daftar_ulasan)

    daftar_kata = gabungan.split()

    kata_unik = set(daftar_kata)

    print("Total jumlah kata:", len(daftar_kata))
    print("Total jumlah kata unik:", len(kata_unik))