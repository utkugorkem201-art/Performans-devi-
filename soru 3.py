# 1. Sayıyı Oku (Kullanıcıdan girdi alma)
sayi = int(input("Bir sayı giriniz: "))

# 2. Kalan = Sayı Mod 2 (Koşul Kontrolü)
if sayi % 2 == 0:
    # Kalan 0 ise (EVET yolu)
    print("Çift")
else:
    # Kalan 0 değilse (HAYIR yolu)
    print("Tek")
