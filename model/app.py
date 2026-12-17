
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Model dosyasını yükle
MODEL_PATH = Path(__file__).parent / "customer_segmentation_model.joblib"
saved = joblib.load(MODEL_PATH)

model = saved["model"]
scaler = saved["scaler"]
features = saved["features"]

# Sayfa ayarları
st.set_page_config(
    page_title="Müşteri Segmentasyonu",
    page_icon="🛍️",
    layout="centered"
)

st.title("🛍️ E-Ticarette Müşteri Segmentasyonu")
st.write(
    "Müşteri alışveriş bilgilerini girerek hangi müşteri "
    "segmentine ait olduğunu öğrenebilirsiniz."
)

st.subheader("Müşteri Bilgileri")

col1, col2 = st.columns(2)

with col1:
    order_count = st.number_input(
        "Toplam sipariş sayısı", min_value=1, value=3
    )
    total_spending = st.number_input(
        "Toplam harcama", min_value=0.0, value=4000.0
    )
    avg_order_value = st.number_input(
        "Ortalama sipariş tutarı", min_value=0.0, value=1200.0
    )
    avg_quantity = st.number_input(
        "Ortalama ürün adedi", min_value=0.0, value=3.0
    )
    avg_discount = st.number_input(
        "Ortalama indirim tutarı", min_value=0.0, value=50.0
    )
    avg_rating = st.number_input(
        "Ortalama memnuniyet puanı",
        min_value=1.0, max_value=5.0, value=4.0
    )

with col2:
    avg_delivery = st.number_input(
        "Ortalama teslimat süresi (gün)",
        min_value=1.0, value=6.5
    )
    avg_session = st.number_input(
        "Ortalama oturum süresi (dakika)",
        min_value=0.0, value=14.0
    )
    avg_pages = st.number_input(
        "Ortalama görüntülenen sayfa sayısı",
        min_value=0.0, value=9.0
    )
    category_count = st.number_input(
        "Alışveriş yapılan kategori sayısı",
        min_value=1, value=3
    )
    payment_count = st.number_input(
        "Kullanılan ödeme yöntemi sayısı",
        min_value=1, value=2
    )

# Segment açıklamaları
segment_names = {
    0: "Düşük Harcama Yapan Müşteriler",
    1: "Sık Alışveriş Yapan Müşteriler",
    2: "Orta Düzey Harcama Yapan Müşteriler",
    3: "Yüksek Harcama Yapan Müşteriler"
}

if st.button("Müşteri Segmentini Tahmin Et", type="primary"):

    customer_data = pd.DataFrame([{
        "Order_Count": order_count,
        "Total_Spending": total_spending,
        "Avg_Order_Value": avg_order_value,
        "Avg_Quantity": avg_quantity,
        "Avg_Discount": avg_discount,
        "Avg_Rating": avg_rating,
        "Avg_Delivery_Days": avg_delivery,
        "Avg_Session_Duration": avg_session,
        "Avg_Pages_Viewed": avg_pages,
        "Category_Count": category_count,
        "Payment_Method_Count": payment_count
    }])[features]

    scaled_data = scaler.transform(customer_data)
    prediction = int(model.predict(scaled_data)[0])

    st.success("Müşteri segmenti başarıyla belirlendi!")

    st.subheader(f"Segment {prediction}")
    st.title(segment_names[prediction])

    st.info(
        "Bu sonuç, girilen müşteri bilgilerinin eğitilmiş "
        "K-Means modelindeki en yakın kümeye atanmasıyla elde edilmiştir."
    )
