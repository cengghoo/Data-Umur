Nama = input("Nama: ")
Umur = int(input("Umur: "))
if Umur >= 18:
    print(F"Hallo {Nama}, Ose Su Basar eee")
else: print(F"Hallo {Nama}, Ose Masih Kacil")
UL = 18 - Umur
if UL > 0:
    print(f"Kamu Akan Tumbuh Dewasa dalam {UL} Tahun")
else: print("Selamat Ose Su Basar")