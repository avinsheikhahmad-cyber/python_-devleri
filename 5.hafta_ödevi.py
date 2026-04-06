students = []

while True:
    name = input("İsim (çıkış: q): ").strip()
    if name.lower() == "q":
        break
    if not name:
        continue

    raw = input("Not (0-100): ").strip()
    if not raw.isdigit():
        continue

    grade = int(raw)
    if not (0 <= grade <= 100):
        continue

    students.append((name, grade))

# eğer liste boş değilse
if students:

    # 1) A'dan Z'ye sırala
    students.sort()
    print("Sıralı:", students)

    # 2) En yüksek
    en_yuksek = max(students, key=lambda x: x[1])
    print("En yüksek:", en_yuksek)

    # 3) En düşük
    en_dusuk = min(students, key=lambda x: x[1])
    print("En düşük:", en_dusuk)

    # 4) Ortalama
    toplam = 0
    for s in students:
        toplam += s[1]

    ortalama = toplam / len(students)
    print("Ortalama:", ortalama)

else:
    print("Hiç veri girilmedi")