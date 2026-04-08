def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        return "Gak bisa bagi nol bos!"
    return a / b

def main():
    print("--- Kalkulator Buatan Sendiri ---")
    print("Menu:")
    print("1. Penambahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")

    while True:
        opsi = input("\nPilih menu (1/2/3/4) atau 'keluar' buat stop: ")

        if opsi.lower() == 'keluar':
            print("Ok, bubar!")
            break

        if opsi in ('1', '2', '3', '4'):
            try:
                angka1 = float(input("Masukkan angka pertama: "))
                angka2 = float(input("Masukkan angka kedua: "))
            except ValueError:
                print("Masukin angka aja ya, jangan yang lain.")
                continue

            if opsi == '1':
                print(f"Hasilnya: {angka1} + {angka2} = {tambah(angka1, angka2)}")
            elif opsi == '2':
                print(f"Hasilnya: {angka1} - {angka2} = {kurang(angka1, angka2)}")
            elif opsi == '3':
                print(f"Hasilnya: {angka1} * {angka2} = {kali(angka1, angka2)}")
            elif opsi == '4':
                hasil = bagi(angka1, angka2)
                print(f"Hasilnya: {angka1} / {angka2} = {hasil}")
        else:
            print("Pilihan gak ada di menu.")

if __name__ == "__main__":
    main()
