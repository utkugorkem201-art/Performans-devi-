# 1. Giriş Değişkenleri (Mesafe ve Hız bilgilerini oku)
mesafe = float(input("Mesafeyi giriniz (km): "))  # Örn: 200
hiz = float(input("Hızı giriniz (km/sa): "))      # Örn: 50

# Sıfıra bölünme hatasını engellemek için kontrol
if hiz > 0:
    # 2. Süreç (Süre = Mesafe / Hız)
    sure = mesafe / hiz
    
    # 3. Çıktı (Süre'yi Yazdır)
    print(f"Varış süresi: {sure} sa")  # Çıktı: 4.0 sa
else:
    print("Hata: Hız 0 veya sıfırdan küçük olamaz!")