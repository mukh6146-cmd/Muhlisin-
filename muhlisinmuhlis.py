print("========================== SELAMAT DATANG ==========================")
print("================= MUHLISIN =================")
print()
print("Program Menghitung Luas Bangun Datar")
print()
print("1. Persegi")
print("2. Jajar Genjang")
print("3. Segitiga")
print()

p = int(input("Silahkan pilih bangun datar yang akan anda hitung : "))

if p == 1:
    print("\nMenghitung Luas Persegi")
    print("Rumus: sisi x sisi")
    s = float(input("Masukkan nilai sisi : "))
    luas = s * s
    print("Luas Persegi =", luas)

elif p == 2:
    print("\nMenghitung Luas Jajar Genjang")
    print("Rumus: alas x tinggi")
    alas = float(input("Masukkan nilai alas : "))
    tinggi = float(input("Masukkan nilai tinggi : "))
    luas = alas * tinggi
    print("Luas Jajar Genjang =", luas)

elif p == 3:
    print("\nMenghitung Luas Segitiga")
    print("Rumus: 1/2 x alas x tinggi")
    alas = float(input("Masukkan nilai alas : "))
    tinggi = float(input("Masukkan nilai tinggi : "))
    luas = 0.5 * alas * tinggi
    print("Luas Segitiga =", luas)

else:
    print("!!!!!!! Anda Salah Memasukkan Pilihan !!!!!")

print("\nTerima kasih sudah menggunakan program ini")
