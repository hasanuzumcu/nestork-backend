"""
EmlakAI - Tahmin ve Açıklama Scripti
Kaydedilmiş modeli yükleyip tahmin + SHAP açıklaması üretir.
"""

import pandas as pd
import shap
from catboost import CatBoostRegressor
try:
    from src.province_prices import PROVINCE_BASE_PRICE_PER_M2
    from src.districts import get_district_multiplier
except ImportError:
    from province_prices import PROVINCE_BASE_PRICE_PER_M2
    from districts import get_district_multiplier

MODEL_PATH = "models/catboost_model.cbm"
FEATURE_NAMES_PATH = "models/feature_names.txt"


def load_model():
    model = CatBoostRegressor()
    model.load_model(MODEL_PATH)
    return model


def load_feature_names():
    with open(FEATURE_NAMES_PATH, "r") as f:
        return f.read().splitlines()


def build_feature_row(input_dict, feature_names):
    """
    Kullanıcıdan gelen ham girdiyi (dict), modelin beklediği
    sütun sırasına dönüştürür.
    """
    row = {}

    # Sayısal / ikili alanları direkt kopyala
    direct_fields = [
        "net_m2", "rooms", "bathrooms", "building_age",
        "floor", "total_floors", "has_balcony",
        "has_parking", "has_elevator", "in_site"
    ]
    for field in direct_fields:
        row[field] = input_dict[field]

    # Konum bilgisini sayısallaştır (il taban fiyatı x ilçe çarpanı)
    province = input_dict["province"]
    district = input_dict.get("district")  # büyükşehir değilse None olabilir

    base_price = PROVINCE_BASE_PRICE_PER_M2.get(province, 25000)

    if district:
        multiplier = get_district_multiplier(province, district)
    else:
        multiplier = 1.0

    row["location_base_price_per_m2"] = base_price * multiplier

    # Türetilmiş alanlar
    row["floor_ratio"] = input_dict["floor"] / input_dict["total_floors"]
    row["is_ground_floor"] = 1 if input_dict["floor"] == 0 else 0
    row["is_top_floor"] = 1 if input_dict["floor"] == input_dict["total_floors"] - 1 else 0

    return pd.DataFrame([row], columns=feature_names)


def predict_price(input_dict):
    """
    Girdi: {
        "province": "İstanbul",
        "district": "Kadıköy",   # büyükşehir değilse bu alan olmayabilir / None olabilir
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
    """
    model = load_model()
    feature_names = load_feature_names()

    X = build_feature_row(input_dict, feature_names)
    prediction = model.predict(X)[0]

    # SHAP açıklaması
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X)[0]

    explanation = []
    for feature, value in zip(feature_names, shap_values):
        if abs(value) > 1000:  # Küçük etkileri gürültü olarak filtrele
            explanation.append({
                "feature": feature,
                "impact": round(float(value), 0)
            })

    explanation.sort(key=lambda x: abs(x["impact"]), reverse=True)

    return {
        "predicted_price": round(float(prediction), 0),
        "explanation": explanation[:10]  # en etkili 10 faktör
    }


if __name__ == "__main__":
    # Test 1: Büyükşehir + ilçe (Kadıköy)
    sample_input_1 = {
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

    result_1 = predict_price(sample_input_1)
    print("--- Test 1: İstanbul / Kadıköy ---")
    print("Tahmini Fiyat:", f"{result_1['predicted_price']:,.0f} TL")
    print("\nFiyatı Etkileyen Faktörler:")
    for item in result_1["explanation"]:
        sign = "+" if item["impact"] > 0 else ""
        print(f"  {item['feature']}: {sign}{item['impact']:,.0f} TL")

    # Test 2: Büyükşehir olmayan il (ilçesiz)
    sample_input_2 = {
        "province": "Sivas",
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

    result_2 = predict_price(sample_input_2)
    print("\n--- Test 2: Sivas (ilçesiz) ---")
    print("Tahmini Fiyat:", f"{result_2['predicted_price']:,.0f} TL")