# Kalkulator Sederhana Python

print("=== KALKULATOR SEDERHANA ===")

# Input angka
angka1 = float(input("Masukkan angka pertama: "))
angka2 = float(input("Masukkan angka kedua: "))

# Pilih operasi
print("\nPilih operasi:")
print("1. Penjumlahan (+)")
print("2. Pengurangan (-)")
print("3. Perkalian (*)")
print("4. Pembagian (/)")

pilihan = input("Masukkan pilihan (1/2/3/4): ")

# Proses perhitungan
if pilihan == "1":
    hasil = angka1 + angka2
    print("Hasil:", hasil)

elif pilihan == "2":
    hasil = angka1 - angka2
    print("Hasil:", hasil)

elif pilihan == "3":
    hasil = angka1 * angka2
    print("Hasil:", hasil)

elif pilihan == "4":
    if angka2 != 0:
        hasil = angka1 / angka2
        print("Hasil:", hasil)
    else:
        print("Error: Tidak bisa membagi dengan nol")

else:
    print("Pilihan tidak valid")
