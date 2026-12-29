# Nestork – Yapay Zeka Destekli Taşınmaz Değerleme API'si

**Nestork Backend**, Türkiye'nin 81 ilindeki konutlar için **CatBoost** regresyon modeliyle tahmini piyasa değeri hesaplayan ve her bir özelliğin fiyata TL bazındaki etkisini **SHAP (SHapley Additive exPlanations)** ile açıklayan bir FastAPI servisidir.

## Nasıl Çalışır?

1. **Veri ve Konum Modellemesi:** 81 il için taban metrekare fiyatları (bölgesel piyasa ve TCMB konut fiyat endeksi referanslarıyla kalibre edilmiş) ile büyükşehirlerde ilçe katman (tier) çarpanları kullanılarak 15.000 örneklik sentetik konut veri seti (`data/emlak_synthetic_dataset.csv`) üretilir.
2. **Özellik Mühendisliği (Feature Engineering):** Ham il ve ilçe bilgisi sayısal `location_base_price_per_m2` özelliğine dönüştürülür; buna ek olarak `floor_ratio` (kat oranı), `is_ground_floor` (zemin kat) ve `is_top_floor` (en üst kat) özellikleri türetilerek toplam 14 girdi oluşturulur.
3. **Model Eğitimi:** Veri %80 eğitim / %20 test olarak ayrılır ve `CatBoostRegressor` (`iterations=300`, `depth=6`, `learning_rate=0.05`, `loss_function=RMSE`) ile eğitilip `models/catboost_model.cbm` olarak kaydedilir.
4. **Açıklanabilir Yapay Zeka (XAI):** Tahmin anında **SHAP** kullanılarak her özelliğin tahmini piyasa değerine pozitif (+) veya negatif (-) katkısı TL cinsinden hesaplanır ve JSON çıktısına eklenir.

## Model Performansı

15.000 örneklik sentetik veri setinin `%20` test ayrımı (3.000 örnek, `seed=42`) üzerinde elde edilen sonuçlar:

| Metrik | Değer |
| :--- | :--- |
| **MAE** | 192.701 TL |
| **RMSE** | 354.822 TL |
| **R²** | 0,9759 |

*(Not: Bu metrikler gerçek ilan verisi yerine TCMB konut fiyat endeksi ve bölgesel piyasa referanslarıyla kalibre edilmiş sentetik veri seti üzerindeki model doğrulamasını yansıtır.)*

## Kullanılan Teknolojiler

- **Dil:** Python 3
- **API & Doğrulama:** FastAPI, Uvicorn, Pydantic
- **Makine Öğrenmesi & XAI:** CatBoost, SHAP, Scikit-learn
- **Veri İşleme:** Pandas, NumPy
- **Konteynerizasyon:** Docker

## Proje Yapısı

```text
nestork-backend/
├── data/
│   ├── emlak_synthetic_dataset.csv    # Üretilen sentetik eğitim veri seti
│   └── tcmb_konut_fiyat_endeksi.csv   # TCMB konut fiyat endeksi referans verisi
├── models/
│   ├── catboost_model.cbm             # Eğitilmiş CatBoost regresyon modeli
│   └── feature_names.txt              # Modelin beklediği 14 özelliğin sırası
├── notebooks/                         # Veri keşfi ve deney defterleri
├── src/
│   ├── main.py                        # FastAPI uygulaması ve /predict endpoint'i
│   ├── train_model.py                 # Veri üretimi, feature engineering ve model eğitimi
│   ├── predict.py                     # Model çıkarımı ve SHAP etki analizi
│   ├── province_prices.py             # 81 il taban m² fiyat referansları
│   ├── districts.py                   # Büyükşehir ilçe çarpanları
│   └── regions.py                     # Bölgesel sınıflandırma verileri
├── Dockerfile
└── requirements.txt
```

## Kurulum ve Çalıştırma

### Yerel Ortamda Çalıştırma

```bash
git clone [https://github.com/hasanuzumcu/nestork-backend.git](https://github.com/hasanuzumcu/nestork-backend.git)
cd nestork-backend

python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

### Modeli Yeniden Eğitme

```bash
python src/train_model.py
```

### Docker ile Çalıştırma

```bash
docker build -t nestork-backend .
docker run -p 8000:8000 nestork-backend
```

API ayağa kalktığında interaktif Swagger arayüzüne `http://127.0.0.1:8000/docs` adresinden ulaşılabilir.

## API Kullanımı
![Swagger API Arayüzü](screenshots/swagger.png)
- `GET /` — Sağlık kontrolü (`{"message": "EmlakAI API çalışıyor"}`)
- `POST /predict` — Konut bilgilerini alır, tahmini piyasa değerini (`predicted_price`) ve SHAP tabanlı özellik etkilerini (`explanation`) döndürür.
  

### Örnek İstek

```json
{
  "province": "İstanbul",
  "district": "Kadıköy",
  "net_m2": 120,
  "rooms": 3,
  "bathrooms": 2,
  "building_age": 8,
  "floor": 4,
  "total_floors": 8,
  "has_balcony": 1,
  "has_parking": 1,
  "has_elevator": 1,
  "in_site": 1
}
```

## İlgili Proje

- **Mobil Uygulama (Flutter):** [nestork-mobile](https://github.com/hasanuzumcu/nestork-mobile)

