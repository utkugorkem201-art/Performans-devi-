# 1. Giriş Değişkeni (Faktöriyeli alınacak sayıyı oku)
sayi = int(input("Faktöriyeli hesaplanacak sayıyı giriniz: ")) # Örn: 5

# Başlangıçta çarpım sonucunu 1 olarak belirliyoruz
faktoriyel = 1

# Negatif sayıların faktöriyeli olmaz, bunu kontrol ediyoruz
if sayi < 0:
    print("Hata: Negatif sayıların faktöriyeli hesaplanamaz!")
elif sayi == 0:
    print("Sonuç: 0! = 1")
else:
    # 2. Süreç (Döngü ile ardışık çarpma işlemi)
    for i in range(1, sayi + 1):
        faktoriyel = faktoriyel * i  # Veya kısaca: faktoriyel *= i

    # 3. Çıktı (Beklenen Çıktıyı Yazdır)
    print(f"Sonuç: {faktoriyel}")   # Çıktı: 120