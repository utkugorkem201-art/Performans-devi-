# 1. Giriş Değişkenleri (Sayıları oku)
sayi1 = float(input("1. sayıyı giriniz: ")) # Örn: 1
sayi2 = float(input("2. sayıyı giriniz: ")) # Örn: 5
sayi3 = float(input("3. sayıyı giriniz: ")) # Örn: 2

# 2. Süreç (Karşılaştırma adımları)
if sayi1 >= sayi2 and sayi1 >= sayi3:
    en_buyuk = sayi1
    if sayi2 >= sayi3:
        orta = sayi2
        en_kucuk = sayi3
    else:
        orta = sayi3
        en_kucuk = sayi2
elif sayi2 >= sayi1 and sayi2 >= sayi3:
    en_buyuk = sayi2
    if sayi1 >= sayi3:
        orta = sayi1
        en_kucuk = sayi3
    else:
        orta = sayi3
        en_kucuk = sayi1
else:
    en_buyuk = sayi3
    if sayi1 >= sayi2:
        orta = sayi1
        en_kucuk = sayi2
    else:
        orta = sayi2
        en_kucuk = sayi1

# 3. Çıktı (Büyükten küçüğe yazdır)
print(f"Sıralama: {en_buyuk}, {orta}, {en_kucuk}") # Çıktı: 5.0, 2.0, 1.0
