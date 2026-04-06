metin=input("metin gir:  ").split()
yasakkelime={"yasak","kötü","spam"}
sonuc=[]
for kelime in metin:
    if kelime not in yasakkelime:
        sonuc.append(kelime)
print("  ".join(sonuc))    