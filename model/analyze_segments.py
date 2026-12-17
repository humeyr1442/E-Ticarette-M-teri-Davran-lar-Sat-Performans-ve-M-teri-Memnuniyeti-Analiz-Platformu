
import pandas as pd

df = pd.read_csv("model/customer_segments_result.csv")

summary = df.groupby("Customer_Segment").agg(
    Musteri_Sayisi=("Customer_ID", "count"),
    Ortalama_Siparis=("Order_Count", "mean"),
    Ortalama_Harcama=("Total_Spending", "mean"),
    Ortalama_Sepet=("Avg_Order_Value", "mean"),
    Ortalama_Indirim=("Avg_Discount", "mean"),
    Ortalama_Memnuniyet=("Avg_Rating", "mean"),
    Ortalama_Teslimat=("Avg_Delivery_Days", "mean")
).round(2)

print("\nMÜŞTERİ SEGMENTLERİNİN ÖZELLİKLERİ")
print(summary.to_string())

summary.to_csv("model/segment_profiles.csv")
print("\nSegment profilleri kaydedildi.")
import matplotlib.pyplot as plt

plt.figure(figsize=(9, 5))

plt.bar(
    summary.index.astype(str),
    summary["Musteri_Sayisi"]
)

plt.title("Müşteri Segmentlerine Göre Dağılım")
plt.xlabel("Müşteri Segmenti")
plt.ylabel("Müşteri Sayısı")

plt.tight_layout()
plt.savefig("model/segment_distribution.png", dpi=300)
plt.show()