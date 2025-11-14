import random
karakter_seti ="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
uzunluk = int(input("sifre uzunluğu giriniz"))
sifre =""
for i in range(uzunluk):
    secilen_karakter = random.choice(karakter_seti)
    sifre =sifre+secilen_karakter

print(sifre)
