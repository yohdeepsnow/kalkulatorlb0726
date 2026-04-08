def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        return "Error: tidak bisa bagi nol"
    return a / b

def modulo(a, b):
    if b == 0:
        return "Error: tidak bisa modulo nol"
    return a % b

def pangkat(a, b):
    return a ** b


def tampilkan_menu():
    print("\n=== KALKULATOR PYTHON ===")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")
    print("5. Modulo (%)")
    print("6. Pangkat (**)")
    print("0. Keluar")


def ambil_input():
    try:
        a = float(input("Masukkan angka pertama: "))
        b = float(input("Masukkan angka kedua: "))
        return a, b
    except ValueError:
        print("Input harus berupa angka!")
        return None, None


def jalankan_kalkulator():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (0-6): ")

        if pilihan == "0":
            print("Terima kasih sudah menggunakan kalkulator!")
            break

        a, b = ambil_input()
        if a is None or b is None:
            continue

        if pilihan == "1":
            hasil = tambah(a, b)
        elif pilihan == "2":
            hasil = kurang(a, b)
        elif pilihan == "3":
            hasil = kali(a, b)
        elif pilihan == "4":
            hasil = bagi(a, b)
        elif pilihan == "5":
            hasil = modulo(a, b)
        elif pilihan == "6":
            hasil = pangkat(a, b)
        else:
            print("Pilihan tidak valid!")
            continue

        print(f"Hasil: {hasil}")


if __name__ == "__main__":
    jalankan_kalkulator()