"""
30 büyükşehrin ilçeleri ve tier sınıflandırması.
Tier çarpanları il taban fiyatına uygulanır.
NOT: Tier ataması genel bilinen bölgesel örüntülere dayanır (merkeze yakınlık,
bilinen prestij algısı), resmi/kesin veri değildir - gerçekçi bir yaklaşıklıktır.
"""

TIER_MULTIPLIERS = {
    1: 1.5,   # Merkezi / prestijli
    2: 1.1,   # Orta-üst
    3: 0.85,  # Standart
    4: 0.6,   # Gelişmekte / uzak
}

METROPOLITAN_DISTRICTS = {
    "İstanbul": {
        "Beşiktaş": 1, "Kadıköy": 1, "Şişli": 1, "Sarıyer": 1, "Bakırköy": 1,
        "Ataşehir": 2, "Üsküdar": 2, "Beyoğlu": 2, "Maltepe": 2, "Kartal": 2,
        "Bahçelievler": 2, "Zeytinburnu": 2, "Beylikdüzü": 2, "Fatih": 2,
        "Küçükçekmece": 3, "Pendik": 3, "Ümraniye": 3, "Bağcılar": 3,
        "Avcılar": 3, "Esenyurt": 3, "Başakşehir": 3, "Sancaktepe": 3,
        "Sultanbeyli": 4, "Sultangazi": 4, "Gaziosmanpaşa": 4, "Esenler": 4,
        "Bayrampaşa": 3, "Güngören": 3, "Eyüpsultan": 3, "Arnavutköy": 4,
        "Çatalca": 4, "Silivri": 4, "Büyükçekmece": 3, "Tuzla": 3,
        "Şile": 4, "Adalar": 2, "Beykoz": 3, "Çekmeköy": 3, "Sultangazi": 4,
    },
    "Ankara": {
        "Çankaya": 1, "Yenimahalle": 2, "Keçiören": 3, "Mamak": 3,
        "Etimesgut": 2, "Sincan": 3, "Altındağ": 3, "Gölbaşı": 2,
        "Pursaklar": 3, "Polatlı": 4, "Kahramankazan": 3, "Elmadağ": 4,
        "Çubuk": 4, "Beypazarı": 4, "Ayaş": 4, "Nallıhan": 4, "Haymana": 4,
        "Bala": 4, "Şereflikoçhisar": 4, "Kızılcahamam": 4, "Güdül": 4,
        "Evren": 4, "Akyurt": 4, "Kalecik": 4, "Çamlıdere": 4,
    },
    "İzmir": {
        "Konak": 1, "Karşıyaka": 1, "Bornova": 2, "Buca": 2, "Çiğli": 2,
        "Bayraklı": 2, "Balçova": 1, "Narlıdere": 1, "Gaziemir": 2,
        "Karabağlar": 3, "Menemen": 3, "Torbalı": 3, "Bergama": 4,
        "Ödemiş": 4, "Tire": 4, "Selçuk": 3, "Urla": 2, "Çeşme": 1,
        "Foça": 3, "Menderes": 3, "Kemalpaşa": 3, "Aliağa": 3,
        "Dikili": 4, "Kınık": 4, "Beydağ": 4, "Kiraz": 4, "Bayındır": 4,
        "Karaburun": 4, "Seferihisar": 3, "Güzelbahçe": 2,
    },
    "Bursa": {
        "Nilüfer": 1, "Osmangazi": 2, "Yıldırım": 2, "Mudanya": 2,
        "Gemlik": 3, "İnegöl": 3, "Gürsu": 3, "Kestel": 3, "Karacabey": 3,
        "Mustafakemalpaşa": 4, "Orhangazi": 3, "İznik": 4, "Yenişehir": 4,
        "Büyükorhan": 4, "Harmancık": 4, "Keles": 4, "Orhaneli": 4, "Değirmisaz": 4,
    },
    "Antalya": {
        "Muratpaşa": 1, "Konyaaltı": 1, "Kepez": 2, "Döşemealtı": 2,
        "Aksu": 2, "Alanya": 2, "Manavgat": 2, "Serik": 3, "Kemer": 2,
        "Kaş": 3, "Kumluca": 3, "Finike": 3, "Gazipaşa": 3, "Demre": 3,
        "Elmalı": 4, "Korkuteli": 4, "Akseki": 4, "Gündoğmuş": 4, "İbradı": 4,
    },
    "Adana": {
        "Seyhan": 2, "Çukurova": 1, "Yüreğir": 3, "Sarıçam": 2,
        "Ceyhan": 3, "Kozan": 4, "İmamoğlu": 4, "Karaisalı": 4,
        "Karataş": 3, "Aladağ": 4, "Feke": 4, "Pozantı": 4, "Saimbeyli": 4,
        "Tufanbeyli": 4, "Yumurtalık": 4,
    },
    "Konya": {
        "Selçuklu": 1, "Meram": 2, "Karatay": 2, "Ereğli": 3, "Akşehir": 4,
        "Beyşehir": 3, "Seydişehir": 4, "Ilgın": 4, "Cihanbeyli": 4,
        "Çumra": 4, "Kulu": 4, "Karapınar": 4, "Bozkır": 4, "Doğanhisar": 4,
        "Hadim": 4, "Hüyük": 4, "Kadınhanı": 4, "Sarayönü": 4, "Taşkent": 4,
        "Yunak": 4, "Altınekin": 4, "Derbent": 4, "Emirgazi": 4,
        "Güneysınır": 4, "Halkapınar": 4, "Tuzlukçu": 4, "Ahırlı": 4,
        "Çeltik": 4,
    },
    "Şanlıurfa": {
        "Eyyübiye": 2, "Haliliye": 2, "Karaköprü": 2, "Siverek": 3,
        "Viranşehir": 4, "Akçakale": 4, "Suruç": 4, "Birecik": 3,
        "Bozova": 4, "Halfeti": 4, "Hilvan": 4, "Ceylanpınar": 4,
        "Harran": 4,
    },
    "Gaziantep": {
        "Şahinbey": 2, "Şehitkamil": 2, "Oğuzeli": 3, "Nizip": 3,
        "İslahiye": 4, "Nurdağı": 4, "Araban": 4, "Karkamış": 4,
        "Yavuzeli": 4,
    },
    "Kocaeli": {
        "İzmit": 2, "Gebze": 2, "Darıca": 2, "Çayırova": 2, "Körfez": 3,
        "Derince": 3, "Gölcük": 3, "Kartepe": 2, "Başiskele": 3,
        "Karamürsel": 4, "Kandıra": 4, "Dilovası": 3,
    },
    "Mersin": {
        "Yenişehir": 2, "Mezitli": 1, "Toroslar": 2, "Akdeniz": 2,
        "Tarsus": 3, "Erdemli": 3, "Silifke": 3, "Anamur": 4,
        "Mut": 4, "Gülnar": 4, "Aydıncık": 4, "Bozyazı": 4, "Çamlıyayla": 4,
    },
    "Diyarbakır": {
        "Kayapınar": 2, "Yenişehir": 2, "Bağlar": 3, "Sur": 2,
        "Ergani": 4, "Silvan": 4, "Bismil": 4, "Çınar": 4, "Çermik": 4,
        "Dicle": 4, "Eğil": 4, "Hani": 4, "Hazro": 4, "Kocaköy": 4,
        "Kulp": 4, "Lice": 4, "Çüngüş": 4,
    },
    "Hatay": {
        "Antakya": 2, "İskenderun": 2, "Defne": 2, "Samandağ": 3,
        "Dörtyol": 3, "Kırıkhan": 3, "Reyhanlı": 4, "Belen": 4,
        "Altınözü": 4, "Arsuz": 3, "Erzin": 4, "Hassa": 4, "Kumlu": 4,
        "Payas": 4, "Yayladağı": 4,
    },
    "Manisa": {
        "Yunusemre": 2, "Şehzadeler": 2, "Akhisar": 3, "Turgutlu": 3,
        "Salihli": 3, "Alaşehir": 4, "Soma": 4, "Kırkağaç": 4,
        "Demirci": 4, "Sarıgöl": 4, "Saruhanlı": 3, "Ahmetli": 4,
        "Gölmarmara": 4, "Gördes": 4, "Köprübaşı": 4, "Kula": 4, "Selendi": 4,
    },
    "Kayseri": {
        "Melikgazi": 2, "Kocasinan": 2, "Talas": 1, "Develi": 4,
        "İncesu": 3, "Hacılar": 3, "Yahyalı": 4, "Bünyan": 4, "Pınarbaşı": 4,
        "Sarıoğlan": 4, "Sarız": 4, "Tomarza": 4, "Felahiye": 4,
        "Özvatan": 4, "Akkışla": 4,
    },
    "Samsun": {
        "İlkadım": 2, "Atakum": 1, "Canik": 2, "Bafra": 3, "Çarşamba": 3,
        "Vezirköprü": 4, "Terme": 4, "Alaçam": 4, "Asarcık": 4,
        "Ayvacık": 4, "Havza": 4, "Kavak": 4, "Ladik": 4, "Ondokuzmayıs": 3,
        "Salıpazarı": 4, "Tekkeköy": 3, "Yakakent": 4,
    },
    "Balıkesir": {
        "Karesi": 2, "Altıeylül": 2, "Ayvalık": 2, "Bandırma": 3,
        "Edremit": 3, "Burhaniye": 3, "Erdek": 3, "Gönen": 4, "Susurluk": 4,
        "Dursunbey": 4, "Bigadiç": 4, "Sındırgı": 4, "İvrindi": 4,
        "Kepsut": 4, "Manyas": 4, "Marmara": 4, "Savaştepe": 4, "Gömeç": 4,
        "Havran": 4, "Balya": 4,
    },
    "Kahramanmaraş": {
        "Onikişubat": 2, "Dulkadiroğlu": 2, "Elbistan": 4, "Afşin": 4,
        "Göksun": 4, "Türkoğlu": 4, "Pazarcık": 4, "Andırın": 4,
        "Çağlayancerit": 4, "Ekinözü": 4, "Nurhak": 4,
    },
    "Van": {
        "İpekyolu": 2, "Tuşba": 2, "Edremit": 2, "Erciş": 4, "Özalp": 4,
        "Muradiye": 4, "Gürpınar": 4, "Çatak": 4, "Bahçesaray": 4,
        "Başkale": 4, "Çaldıran": 4, "Gevaş": 4, "Saray": 4,
    },
    "Aydın": {
        "Efeler": 2, "Kuşadası": 1, "Didim": 2, "Söke": 3, "Nazilli": 3,
        "İncirliova": 3, "Germencik": 4, "Bozdoğan": 4, "Çine": 4,
        "Karacasu": 4, "Koçarlı": 4, "Kuyucak": 4, "Sultanhisar": 4,
        "Yenipazar": 4, "Buharkent": 4, "Karpuzlu": 4,
    },
    "Denizli": {
        "Pamukkale": 2, "Merkezefendi": 2, "Çivril": 4, "Acıpayam": 4,
        "Tavas": 4, "Honaz": 3, "Buldan": 4, "Sarayköy": 4, "Çal": 4,
        "Çameli": 4, "Çardak": 4, "Bekilli": 4, "Beyağaç": 4, "Baklan": 4,
        "Güney": 4, "Kale": 4, "Serinhisar": 4,
    },
    "Muğla": {
        "Menteşe": 2, "Bodrum": 1, "Fethiye": 2, "Marmaris": 1,
        "Milas": 3, "Datça": 2, "Ortaca": 3, "Dalaman": 3, "Köyceğiz": 3,
        "Ula": 4, "Yatağan": 4, "Kavaklıdere": 4, "Seydikemer": 4,
    },
    "Sakarya": {
        "Adapazarı": 2, "Serdivan": 2, "Erenler": 2, "Arifiye": 2,
        "Hendek": 3, "Akyazı": 3, "Karasu": 3, "Geyve": 4, "Pamukova": 4,
        "Söğütlü": 4, "Ferizli": 4, "Kaynarca": 4, "Kocaali": 4,
        "Sapanca": 3, "Taraklı": 4,
    },
    "Tekirdağ": {
        "Süleymanpaşa": 2, "Çorlu": 2, "Çerkezköy": 2, "Kapaklı": 2,
        "Malkara": 4, "Hayrabolu": 4, "Muratlı": 4, "Saray": 4,
        "Marmaraereğlisi": 3, "Şarköy": 4,
    },
    "Ordu": {
        "Altınordu": 2, "Ünye": 3, "Fatsa": 3, "Perşembe": 4,
        "Gölköy": 4, "Korgan": 4, "Kumru": 4, "Mesudiye": 4, "Akkuş": 4,
        "Aybastı": 4, "Çamaş": 4, "Çatalpınar": 4, "Çaybaşı": 4,
        "Gülyalı": 4, "Gürgentepe": 4, "İkizce": 4, "Kabadüz": 4,
        "Kabataş": 4, "Çamlıca": 4, "Ulubey": 4,
    },
    "Malatya": {
        "Battalgazi": 2, "Yeşilyurt": 2, "Doğanşehir": 4, "Akçadağ": 4,
        "Hekimhan": 4, "Darende": 4, "Pütürge": 4, "Arapgir": 4,
        "Arguvan": 4, "Kale": 4, "Kuluncak": 4, "Yazıhan": 4,
    },
    "Erzurum": {
        "Yakutiye": 2, "Palandöken": 2, "Aziziye": 3, "Pasinler": 4,
        "Horasan": 4, "Oltu": 4, "Ilıca": 4, "Aşkale": 4, "Çat": 4,
        "Hınıs": 4, "İspir": 4, "Karaçoban": 4, "Karayazı": 4,
        "Köprüköy": 4, "Narman": 4, "Olur": 4, "Pazaryolu": 4,
        "Şenkaya": 4, "Tekman": 4, "Tortum": 4, "Uzundere": 4,
    },
    "Trabzon": {
        "Ortahisar": 2, "Akçaabat": 3, "Yomra": 2, "Arsin": 3,
        "Araklı": 3, "Of": 4, "Sürmene": 4, "Vakfıkebir": 4, "Maçka": 3,
        "Beşikdüzü": 4, "Çarşıbaşı": 4, "Çaykara": 4, "Dernekpazarı": 4,
        "Düzköy": 4, "Hayrat": 4, "Köprübaşı": 4, "Şalpazarı": 4, "Tonya": 4,
    },
    "Mardin": {
        "Artuklu": 2, "Kızıltepe": 3, "Midyat": 3, "Nusaybin": 4,
        "Derik": 4, "Mazıdağı": 4, "Ömerli": 4, "Savur": 4, "Dargeçit": 4,
        "Yeşilli": 4,
    },
    "Eskişehir": {
        "Tepebaşı": 2, "Odunpazarı": 2, "Sivrihisar": 4, "Çifteler": 4,
        "İnönü": 4, "Mahmudiye": 4, "Alpu": 4, "Beylikova": 4,
        "Günyüzü": 4, "Han": 4, "Mihalgazi": 4, "Mihalıççık": 4,
        "Sarıcakaya": 4, "Seyitgazi": 4, "Çukurhisar": 4, "Gürsu": 4,
    },
}


def get_district_multiplier(province, district):
    """Bir ilçenin fiyat çarpanını döndürür."""
    if province not in METROPOLITAN_DISTRICTS:
        return TIER_MULTIPLIERS[3]  # büyükşehir değilse standart varsay

    tier = METROPOLITAN_DISTRICTS[province].get(district)
    if tier is None:
        return TIER_MULTIPLIERS[3]

    return TIER_MULTIPLIERS[tier]


if __name__ == "__main__":
    total_districts = sum(len(d) for d in METROPOLITAN_DISTRICTS.values())
    print(f"Toplam büyükşehir sayısı: {len(METROPOLITAN_DISTRICTS)}")
    print(f"Toplam ilçe sayısı: {total_districts}")

    # Test
    print("\nÖrnek testler:")
    print("İstanbul - Kadıköy:", get_district_multiplier("İstanbul", "Kadıköy"))
    print("İstanbul - Sultangazi:", get_district_multiplier("İstanbul", "Sultangazi"))
    print("Konya - Selçuklu:", get_district_multiplier("Konya", "Selçuklu"))