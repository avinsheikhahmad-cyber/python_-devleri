cumle=input("cümle gir : ").split()
sayac={}
for kelime in cumle:
    if kelime in sayac:
        sayac[kelime] +=1
    else:
        sayac[kelime] =1
sirali=sorted(sayac.items(),key=lambda x: x[1],)
print(sirali[:3])