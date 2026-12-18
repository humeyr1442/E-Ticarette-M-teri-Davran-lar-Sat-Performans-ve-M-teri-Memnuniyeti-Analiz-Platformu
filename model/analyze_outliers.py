
import duckdb
import pandas as pd

con = duckdb.connect("local_ecommerce.duckdb", read_only=True)

df = con.execute("""
SELECT *
FROM customer_segments
""").fetchdf()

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

print("\nDEĞİŞKEN DAĞILIMLARI VE AYKIRI DEĞER ANALİZİ")

results = []

for col in features:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outliers = ((df[col] < lower) | (df[col] > upper)).sum()

    results.append({
        "Degisken": col,
        "Minimum": round(df[col].min(), 2),
        "Ortalama": round(df[col].mean(), 2),
        "Medyan": round(df[col].median(), 2),
        "Maksimum": round(df[col].max(), 2),
        "Aykiri_Deger_Sayisi": outliers
    })

result_df = pd.DataFrame(results)

print(result_df.to_string(index=False))

result_df.to_csv(
    "model/outlier_analysis.csv",
    index=False
)

print("\nAnaliz model/outlier_analysis.csv dosyasına kaydedildi.")
