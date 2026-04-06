import random

secret = random.randint(1,100)
attempts = 0

while True:
    guess = int(input("1-100 arası tahmin et: "))
    attempts += 1

    if guess < secret:
        print("Daha büyük")
    elif guess > secret:
        print("Daha küçük")
    else:
        print("Bildin! Deneme:", attempts)
        break