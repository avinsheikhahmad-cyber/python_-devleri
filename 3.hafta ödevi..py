print("1- Çarpma")
print("2- Bölme")

secim = input("Seçim: ")

a = int(input("1. sayı: "))
b = int(input("2. sayı: "))

if secim == "1":
    print("Sonuç:", a * b)

elif secim == "2":
    if b == 0:
        print("0'a bölünmez!")
    else:
        print("Sonuç:", a / b)