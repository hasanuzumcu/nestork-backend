"""
81 il için ortalama m² fiyat tablosu.
Kaynak: Emlakjet/Endeksa Temmuz 2026 Konut Değer Raporu (gerçek çıpa illeri)
+ bilinen bölgesel fiyat örüntülerine dayalı tahmini değerler (diğer iller).
NOT: Bu tam resmi bir kaynak değildir, gerçekçi bir yaklaşıklıktır.
"""

PROVINCE_BASE_PRICE_PER_M2 = {
    # --- Gerçek veri (Emlakjet/Endeksa, Temmuz 2026) ---
    "Muğla": 87244,
    "İstanbul": 65078,
    "Antalya": 55495,
    "İzmir": 53974,
    "Çanakkale": 53387,
    "Ankara": 38674,
    "Bursa": 36083,

    # --- Ege/Akdeniz - turizm bölgesi, yüksek fiyat ---
    "Aydın": 48000,
    "Denizli": 34000,
    "Isparta": 28000,
    "Burdur": 26000,
    "Mersin": 32000,
    "Hatay": 24000,

    # --- Marmara - yüksek/orta-yüksek ---
    "Kocaeli": 33000,
    "Yalova": 40000,
    "Tekirdağ": 32000,
    "Sakarya": 27000,
    "Bilecik": 24000,
    "Balıkesir": 35000,
    "Edirne": 26000,
    "Kırklareli": 24000,

    # --- İç Anadolu - orta ---
    "Konya": 24000,
    "Kayseri": 23000,
    "Eskişehir": 28000,
    "Karaman": 20000,
    "Kırıkkale": 19000,
    "Aksaray": 19000,
    "Niğde": 18000,
    "Nevşehir": 26000,  # turizm etkisi (Kapadokya)
    "Kırşehir": 17000,
    "Sivas": 18000,
    "Yozgat": 16000,
    "Çankırı": 17000,

    # --- Karadeniz ---
    "Zonguldak": 22000,
    "Karabük": 20000,
    "Bartın": 24000,
    "Kastamonu": 20000,
    "Sinop": 22000,
    "Samsun": 26000,
    "Tokat": 17000,
    "Çorum": 17000,
    "Amasya": 18000,
    "Trabzon": 30000,
    "Ordu": 25000,
    "Giresun": 22000,
    "Rize": 32000,
    "Artvin": 24000,
    "Gümüşhane": 16000,
    "Bolu": 26000,
    "Düzce": 22000,

    # --- Ege (iç) ---
    "Manisa": 24000,
    "Afyonkarahisar": 19000,
    "Kütahya": 18000,
    "Uşak": 18000,

    # --- Akdeniz (diğer) ---
    "Kahramanmaraş": 18000,
    "Osmaniye": 18000,
    "Adana": 26000,

    # --- Güneydoğu Anadolu ---
    "Gaziantep": 20000,
    "Şanlıurfa": 16000,
    "Adıyaman": 15000,
    "Kilis": 15000,
    "Diyarbakır": 18000,
    "Mardin": 15000,
    "Batman": 15000,
    "Şırnak": 14000,
    "Siirt": 14000,

    # --- Doğu Anadolu ---
    "Malatya": 17000,
    "Elazığ": 17000,
    "Bingöl": 14000,
    "Tunceli": 15000,
    "Van": 16000,
    "Muş": 13000,
    "Bitlis": 13000,
    "Hakkari": 13000,
    "Erzurum": 16000,
    "Erzincan": 15000,
    "Bayburt": 14000,
    "Ağrı": 13000,
    "Kars": 14000,
    "Iğdır": 14000,
    "Ardahan": 13000,
}

if __name__ == "__main__":
    print(f"Toplam il sayısı: {len(PROVINCE_BASE_PRICE_PER_M2)}")
    sorted_prices = sorted(PROVINCE_BASE_PRICE_PER_M2.items(), key=lambda x: -x[1])
    print("\n--- En pahalı 10 il ---")
    for province, price in sorted_prices[:10]:
        print(f"{province}: {price:,} TL/m²")
    print("\n--- En ucuz 10 il ---")
    for province, price in sorted_prices[-10:]:
        print(f"{province}: {price:,} TL/m²")