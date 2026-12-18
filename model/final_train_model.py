
import duckdb
import pandas as pd
import joblib
from pathlib import Path
from sklearn.preprocessing import RobustScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score

# Dosya yolları
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR.parent / "local_ecommerce.duckdb"

# Veriyi oku
con = duckdb.connect(str(DB_PATH), read_only=True)
df = con.execute("SELECT * FROM customer_segments").fetchdf()
con.close()

print(f"Veri yüklendi: {len(df)} müşteri")

# Model özellikleri
features = [
    "Order_Count",
    "Avg_Order_Value",
    "Avg_Quantity",
    "Avg_Discount"
]

X = df[features].copy()

# Winsorization sınırlarını hesapla ve sakla
winsor_limits = {}

for col in features:
    lower = X[col].quantile(0.01)
    upper = X[col].quantile(0.99)

    winsor_limits[col] = {
        "lower": float(lower),
        "upper": float(upper)
    }

    X[col] = X[col].clip(lower=lower, upper=upper)

# Ölçeklendirme
scaler = RobustScaler()
X_scaled = scaler.fit_transform(X)

# Final K-Means modeli
model = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=20
)

labels = model.fit_predict(X_scaled)

# Model performansı
silhouette = silhouette_score(X_scaled, labels)
db_score = davies_bouldin_score(X_scaled, labels)

# Model paketini kaydet
model_package = {
    "model": model,
    "scaler": scaler,
    "features": features,
    "winsor_limits": winsor_limits,
    "n_clusters": 4,
    "random_state": 42,
    "silhouette_score": float(silhouette),
    "davies_bouldin_score": float(db_score)
}

model_path = BASE_DIR / "final_customer_segmentation_model.joblib"
joblib.dump(model_package, model_path)

# Müşteri segmentlerini kaydet
df["Segment"] = labels

results_path = BASE_DIR / "final_customer_segments.csv"
df.to_csv(results_path, index=False)

# Segment profillerini kaydet
profile_columns = [
    "Order_Count",
    "Total_Spending",
    "Avg_Order_Value",
    "Avg_Quantity",
    "Avg_Discount",
    "Avg_Rating",
    "Avg_Delivery_Days",
    "Avg_Session_Duration",
    "Avg_Pages_Viewed",
    "Category_Count",
    "Payment_Method_Count"
]

profiles = df.groupby("Segment")[profile_columns].mean().round(2)

profiles.to_csv(BASE_DIR / "final_segment_profiles.csv")

# Sonuçları göster
print("\nFINAL MODEL PERFORMANSI")
print(f"Silhouette Score: {silhouette:.5f}")
print(f"Davies-Bouldin Score: {db_score:.5f}")

print("\nSEGMENT MÜŞTERİ SAYILARI")
print(df["Segment"].value_counts().sort_index())

print("\nSEGMENT PROFİLLERİ")
print(profiles.to_string())

print("\nKAYDEDİLEN DOSYALAR")
print(model_path)
print(results_path)
print(BASE_DIR / "final_segment_profiles.csv")

print("\nFinal model eğitimi tamamlandı.")
