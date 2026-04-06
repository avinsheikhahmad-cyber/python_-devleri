notu = int(input("Not gir (0-100): "))

if 0 <= notu <= 100:
    if notu >= 90:
        print("AA")
    elif notu >= 80:
        print("BB")
    elif notu >= 70:
        print("CC")
    elif notu >= 60:
        print("DD")
    else:
        print("FF")
else:
    print("Geçersiz not")