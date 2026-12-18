
import duckdb
import pandas as pd
from sklearn.preprocessing import RobustScaler
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import silhouette_score, davies_bouldin_score

# Veriyi oku
con = duckdb.connect("local_ecommerce.duckdb", read_only=True)
df = con.execute("SELECT * FROM customer_segments").fetchdf()
con.close()

features = [
    "Order_Count",
    "Avg_Order_Value",
    "Avg_Quantity",
    "Avg_Discount"
]

X = df[features].copy()

# Winsorization
for col in features:
    lower = X[col].quantile(0.01)
    upper = X[col].quantile(0.99)
    X[col] = X[col].clip(lower=lower, upper=upper)

# Ölçeklendirme
scaler = RobustScaler()
X_scaled = scaler.fit_transform(X)

results = []

for k in range(2, 9):
    model = AgglomerativeClustering(n_clusters=k)
    labels = model.fit_predict(X_scaled)

    counts = pd.Series(labels).value_counts()

    silhouette = silhouette_score(X_scaled, labels)
    db_score = davies_bouldin_score(X_scaled, labels)

    results.append({
        "Algorithm": "Agglomerative",
        "K": k,
        "Silhouette": round(silhouette, 5),
        "Davies_Bouldin": round(db_score, 5),
        "Min_Cluster": int(counts.min()),
        "Max_Cluster": int(counts.max()),
        "Min_Cluster_Percent": round(
            counts.min() / len(df) * 100, 2
        ),
        "Max_Cluster_Percent": round(
            counts.max() / len(df) * 100, 2
        )
    })

results_df = pd.DataFrame(results)

print("\nAGGLOMERATIVE KÜME SAYISI KARŞILAŞTIRMASI")
print(results_df.to_string(index=False))

results_df.to_csv(
    "model/final_agglomerative_selection_results.csv",
    index=False
)

print("\nAgglomerative analizi tamamlandı.")
