"""
İl -> TCMB Bölge Kodu eşleştirmesi
TCMB'nin EVDS'de yayınladığı bölgesel Konut Fiyat Endeksi (KFE) gruplamasına göre.
"""

PROVINCE_TO_TCMB_REGION = {
    # TR10 - İstanbul
    "İstanbul": "TR10",

    # TR51 - Ankara
    "Ankara": "TR51",

    # TR31 - İzmir
    "İzmir": "TR31",

    # TR21 - Tekirdağ, Edirne, Kırklareli
    "Tekirdağ": "TR21", "Edirne": "TR21", "Kırklareli": "TR21",

    # TR22 - Balıkesir, Çanakkale
    "Balıkesir": "TR22", "Çanakkale": "TR22",

    # TR32 - Aydın, Denizli, Muğla
    "Aydın": "TR32", "Denizli": "TR32", "Muğla": "TR32",

    # TR33 - Manisa, Afyonkarahisar, Kütahya, Uşak
    "Manisa": "TR33", "Afyonkarahisar": "TR33", "Kütahya": "TR33", "Uşak": "TR33",

    # TR41 - Bursa, Eskişehir, Bilecik
    "Bursa": "TR41", "Eskişehir": "TR41", "Bilecik": "TR41",

    # TR42 - Kocaeli, Sakarya, Düzce, Bolu, Yalova
    "Kocaeli": "TR42", "Sakarya": "TR42", "Düzce": "TR42", "Bolu": "TR42", "Yalova": "TR42",

    # TR52 - Konya, Karaman
    "Konya": "TR52", "Karaman": "TR52",

    # TR61 - Antalya, Isparta, Burdur
    "Antalya": "TR61", "Isparta": "TR61", "Burdur": "TR61",

    # TR62 - Adana, Mersin
    "Adana": "TR62", "Mersin": "TR62",

    # TR63 - Hatay, Kahramanmaraş, Osmaniye
    "Hatay": "TR63", "Kahramanmaraş": "TR63", "Osmaniye": "TR63",

    # TR7 - İç Anadolu (Kırıkkale, Aksaray, Niğde, Nevşehir, Kırşehir, Kayseri, Sivas, Yozgat)
    "Kırıkkale": "TR7", "Aksaray": "TR7", "Niğde": "TR7", "Nevşehir": "TR7",
    "Kırşehir": "TR7", "Kayseri": "TR7", "Sivas": "TR7", "Yozgat": "TR7",

    # TR8 - Karadeniz (Zonguldak, Karabük, Bartın, Kastamonu, Çankırı, Sinop, Samsun, Tokat, Çorum, Amasya)
    "Zonguldak": "TR8", "Karabük": "TR8", "Bartın": "TR8", "Kastamonu": "TR8",
    "Çankırı": "TR8", "Sinop": "TR8", "Samsun": "TR8", "Tokat": "TR8",
    "Çorum": "TR8", "Amasya": "TR8",

    # TR9 - Doğu Karadeniz (Trabzon, Ordu, Giresun, Rize, Artvin, Gümüşhane)
    "Trabzon": "TR9", "Ordu": "TR9", "Giresun": "TR9", "Rize": "TR9",
    "Artvin": "TR9", "Gümüşhane": "TR9",

    # TRA - Kuzeydoğu Anadolu (Erzurum, Erzincan, Bayburt, Ağrı, Kars, Iğdır, Ardahan)
    "Erzurum": "TRA", "Erzincan": "TRA", "Bayburt": "TRA", "Ağrı": "TRA",
    "Kars": "TRA", "Iğdır": "TRA", "Ardahan": "TRA",

    # TRB - Ortadoğu Anadolu (Malatya, Elazığ, Bingöl, Tunceli, Van, Muş, Bitlis, Hakkari)
    "Malatya": "TRB", "Elazığ": "TRB", "Bingöl": "TRB", "Tunceli": "TRB",
    "Van": "TRB", "Muş": "TRB", "Bitlis": "TRB", "Hakkari": "TRB",

    # TRC - Güneydoğu Anadolu (Gaziantep, Adıyaman, Kilis, Şanlıurfa, Diyarbakır, Mardin, Batman, Şırnak, Siirt)
    "Gaziantep": "TRC", "Adıyaman": "TRC", "Kilis": "TRC", "Şanlıurfa": "TRC",
    "Diyarbakır": "TRC", "Mardin": "TRC", "Batman": "TRC", "Şırnak": "TRC", "Siirt": "TRC",
}

print(f"Toplam il sayısı: {len(PROVINCE_TO_TCMB_REGION)}")