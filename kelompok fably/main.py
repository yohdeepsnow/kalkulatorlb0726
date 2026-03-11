# Kalkulator unik: + jadi -, x jadi /

def kalkulator():
    print("=== Kalkulator ===")

    angka1 = float(input("Masukkan angka pertama: "))
    operator = input("Masukkan operator (+, -, x, /): ")
    angka2 = float(input("Masukkan angka kedua: "))

    if operator == "+":
        hasil = angka1 - angka2
    elif operator == "-":
        hasil = angka1 + angka2
    elif operator == "x":
        if angka2 != 0:
            hasil = angka1 / angka2
        else:
            print("Error: Tidak bisa dibagi dengan nol!")
            return
    elif operator == "/":
        if angka2 != 0:
            hasil = angka1 * angka2
        else:
            print("Error: Tidak bisa dibagi dengan nol!")
            return
    else:
        print("Operator tidak valid!")
        return

    print("Hasil:", hasil)

kalkulator()