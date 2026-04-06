sayi = 77
while True:
   tahmin = int(input("1-100 arası tahmin et: "))
   if tahmin<sayi:
    print("Daha büyük")
   elif tahmin>sayi:
    print("Daha küçük")
   else:
    print("Tebrikler bildin")       
    break