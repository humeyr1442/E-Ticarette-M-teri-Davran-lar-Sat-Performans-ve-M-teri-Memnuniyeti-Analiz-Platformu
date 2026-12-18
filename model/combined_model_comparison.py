
import pandas as pd

kmeans = pd.read_csv(
    "model/final_cluster_selection_results.csv"
)

agglomerative = pd.read_csv(
    "model/final_agglomerative_selection_results.csv"
)

comparison = pd.concat(
    [kmeans, agglomerative],
    ignore_index=True
)

comparison = comparison.sort_values(
    by=["K", "Algorithm"]
)

comparison.to_csv(
    "model/combined_model_comparison.csv",
    index=False
)

print("\nBİRLEŞTİRİLMİŞ MODEL KARŞILAŞTIRMASI")
print(comparison.to_string(index=False))

print("\nKarşılaştırma dosyası kaydedildi.")
