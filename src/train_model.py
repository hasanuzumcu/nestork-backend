"""
EmlakAI - Model Eğitim Scripti
Veri üretimi + feature engineering + CatBoost eğitimi + model kaydetme
Çalıştırmak için: python src/train_model.py
"""

import numpy as np
import pandas as pd
from catboost import CatBoostRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from province_prices import PROVINCE_BASE_PRICE_PER_M2
from districts import METROPOLITAN_DISTRICTS, get_district_multiplier


def get_location_multiplier(province, district):
    """
    İl büyükşehirse ve ilçe belirtilmişse ilçe tier çarpanını döndürür.
    İl büyükşehir değilse veya ilçe belirtilmemişse çarpan 1.0 (il ortalaması).
    """
    if province in METROPOLITAN_DISTRICTS and district:
        return get_district_multiplier(province, district)
    return 1.0


# ----------------------------
# 1. SENTETİK VERİ ÜRETİMİ
# ----------------------------

def generate_synthetic_data(n_samples=15000, seed=42):
    np.random.seed(seed)

    # Artık 81 ilin tamamı - büyükşehir olanlar ilçe detaylı, diğerleri il bazlı
    provinces = list(PROVINCE_BASE_PRICE_PER_M2.keys())

    data = []
    for _ in range(n_samples):
        province = np.random.choice(provinces)

        if province in METROPOLITAN_DISTRICTS:
            district_options = list(METROPOLITAN_DISTRICTS[province].keys())
            district = np.random.choice(district_options)
        else:
            district = None  # büyükşehir değil, ilçe detayı yok

        district_multiplier = get_location_multiplier(province, district)
        province_base_price = PROVINCE_BASE_PRICE_PER_M2.get(province, 25000)
        base_price_per_m2 = province_base_price * district_multiplier

        net_m2 = np.random.randint(50, 220)
        rooms = np.random.choice([1, 2, 3, 4, 5], p=[0.1, 0.25, 0.35, 0.2, 0.1])
        building_age = np.random.randint(0, 40)
        floor = np.random.randint(0, 15)
        total_floors = floor + np.random.randint(1, 10)
        bathrooms = np.random.choice([1, 2, 3], p=[0.5, 0.4, 0.1])
        has_balcony = np.random.choice([0, 1], p=[0.3, 0.7])
        has_parking = np.random.choice([0, 1], p=[0.4, 0.6])
        has_elevator = np.random.choice([0, 1], p=[0.35, 0.65])
        in_site = np.random.choice([0, 1], p=[0.5, 0.5])

        price = base_price_per_m2 * net_m2
        price *= (1 - building_age * 0.007)

        if floor == 0:
            price *= 0.95
        elif floor >= total_floors - 1:
            price *= 0.97
        else:
            price *= 1.02

        if has_balcony:
            price *= 1.03
        if has_parking:
            price *= 1.05
        if has_elevator:
            price *= 1.04
        if in_site:
            price *= 1.06
        if bathrooms >= 2:
            price *= 1.03

        noise = np.random.normal(1, 0.08)
        price *= noise

        data.append({
            "province": province,
            "district": district,
            "net_m2": net_m2,
            "rooms": rooms,
            "bathrooms": bathrooms,
            "building_age": building_age,
            "floor": floor,
            "total_floors": total_floors,
            "has_balcony": has_balcony,
            "has_parking": has_parking,
            "has_elevator": has_elevator,
            "in_site": in_site,
            "price": round(price, -3)
        })

    return pd.DataFrame(data)


# ----------------------------
# 2. FEATURE ENGINEERING
# ----------------------------

def feature_engineering(df):
    df_fe = df.copy()

    # Konum bilgisini tek bir sayısal özelliğe dönüştür
    df_fe['location_base_price_per_m2'] = df_fe.apply(
        lambda row: PROVINCE_BASE_PRICE_PER_M2.get(row['province'], 25000)
                    * get_location_multiplier(row['province'], row['district']),
        axis=1
    )

    # Kat oranı ve ek özellikler
    df_fe['floor_ratio'] = df_fe['floor'] / df_fe['total_floors']
    df_fe['is_ground_floor'] = (df_fe['floor'] == 0).astype(int)
    df_fe['is_top_floor'] = (df_fe['floor'] == df_fe['total_floors'] - 1).astype(int)

    # Ham province/district sütunlarını artık modele vermeyeceğiz
    # (bilgi zaten location_base_price_per_m2 içinde sayısallaştı)
    df_fe = df_fe.drop(columns=['province', 'district'])

    return df_fe


# ----------------------------
# 3. MODEL EĞİTİMİ
# ----------------------------

def train_model():
    print("1. Sentetik veri üretiliyor...")
    df = generate_synthetic_data()
    df.to_csv("data/emlak_synthetic_dataset.csv", index=False)

    print("2. Feature engineering uygulanıyor...")
    df_fe = feature_engineering(df)

    X = df_fe.drop(columns=['price'])
    y = df_fe['price']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    print("3. CatBoost modeli eğitiliyor...")
    model = CatBoostRegressor(
        iterations=300,
        learning_rate=0.05,
        depth=6,
        random_state=42,
        verbose=0
    )
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)

    print("\n--- Model Performansı ---")
    print(f"MAE:  {mae:,.0f} TL")
    print(f"RMSE: {rmse:,.0f} TL")
    print(f"R²:   {r2:.4f}")

    print("\n4. Model kaydediliyor...")
    model.save_model("models/catboost_model.cbm")

    feature_names = X.columns.tolist()
    with open("models/feature_names.txt", "w") as f:
        f.write("\n".join(feature_names))

    print("Model başarıyla kaydedildi: models/catboost_model.cbm")
    print("Feature isimleri kaydedildi: models/feature_names.txt")

    return model, X_test, y_test


if __name__ == "__main__":
    train_model()