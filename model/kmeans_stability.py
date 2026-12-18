
import duckdb
import pandas as pd
from sklearn.preprocessing import RobustScaler
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score

# Veriyi oku
con = duckdb.connect("local_ecommerce.duckdb", read_only=True)
df = con.execute("SELECT * FROM customer_segments").fetchdf()
con.close()

# Model özellikleri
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

# Farklı başlangıçlarla modelleri karşılaştır
seeds = [21, 42, 100, 202, 500]
labels_list = []
results = []

for seed in seeds:
    model = KMeans(
        n_clusters=4,
        random_state=seed,
        n_init=20
    )

    labels = model.fit_predict(X_scaled)
    labels_list.append(labels)

    counts = pd.Series(labels).value_counts().sort_index()

    results.append({
        "Random_State": seed,
        "Silhouette": __import__(
            "sklearn.metrics"
        ).metrics.silhouette_score(X_scaled, labels),
        "Cluster_Counts": str(counts.to_dict())
    })

    print(f"\nRandom State: {seed}")
    print("Küme dağılımı:")
    print(counts)

# Modeller arası benzerlik
print("\nMODEL KARARLILIK KARŞILAŞTIRMASI")

for i in range(len(seeds)):
    for j in range(i + 1, len(seeds)):
        ari = adjusted_rand_score(
            labels_list[i],
            labels_list[j]
        )

        print(
            f"Seed {seeds[i]} - Seed {seeds[j]}: "
            f"ARI = {ari:.5f}"
        )

pd.DataFrame(results).to_csv(
    "model/kmeans_stability_results.csv",
    index=False
)

print("\nKararlılık analizi tamamlandı.")
