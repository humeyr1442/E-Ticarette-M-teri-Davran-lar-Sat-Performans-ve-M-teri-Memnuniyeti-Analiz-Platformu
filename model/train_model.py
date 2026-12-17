
import duckdb
import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score, davies_bouldin_score

# Verileri DuckDB'den al
con = duckdb.connect("local_ecommerce.duckdb", read_only=True)
df = con.execute("SELECT * FROM customer_segments").fetchdf()
con.close()

# Modelde kullanılacak değişkenler
features = [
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

X = df[features]

# Değişkenleri ölçeklendir
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# K-Means modeli
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
kmeans_labels = kmeans.fit_predict(X_scaled)

# Agglomerative Clustering modeli
agg = AgglomerativeClustering(n_clusters=4)
agg_labels = agg.fit_predict(X_scaled)

# Modelleri değerlendir
results = []

for name, labels in [
    ("K-Means", kmeans_labels),
    ("Agglomerative Clustering", agg_labels)
]:
    results.append({
        "Model": name,
        "Silhouette_Score": silhouette_score(X_scaled, labels),
        "Davies_Bouldin_Score": davies_bouldin_score(X_scaled, labels)
    })

results_df = pd.DataFrame(results)

print("\nMODEL KARŞILAŞTIRMA SONUÇLARI")
print(results_df.to_string(index=False))

# K-Means sonuçlarını müşteri tablosuna ekle
df["Customer_Segment"] = kmeans_labels
df.to_csv("model/customer_segments_result.csv", index=False)

print("\nMüşteri segment sonuçları kaydedildi.")
print("\nSegment dağılımı:")
print(df["Customer_Segment"].value_counts().sort_index())

import joblib

# Uygulamada kullanılacak modeli ve ölçekleyiciyi kaydet
joblib.dump(
    {
        "model": kmeans,
        "scaler": scaler,
        "features": features
    },
    "model/customer_segmentation_model.joblib"
)

print("\nK-Means modeli ve ölçekleyici kaydedildi.")