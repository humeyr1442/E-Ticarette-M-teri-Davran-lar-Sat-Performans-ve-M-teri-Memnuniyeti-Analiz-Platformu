
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Final model dosyasını yükle
MODEL_PATH = Path(__file__).parent / "final_customer_segmentation_model.joblib"
saved = joblib.load(MODEL_PATH)

model = saved["model"]
scaler = saved["scaler"]
features = saved["features"]
winsor_limits = saved["winsor_limits"]

# Sayfa ayarları
st.set_page_config(
    page_title="Müşteri Segmentasyonu",
    page_icon="🛍️",
    layout="centered"
)

st.title("🛍️ E-Ticarette Müşteri Segmentasyonu")

st.write(
    "Müşterilerin alışveriş bilgilerini analiz ederek "
    "hangi müşteri segmentine ait olduklarını belirleyen "
    "makine öğrenmesi uygulaması."
)

st.info(
    "Model; sipariş sayısı, ortalama sipariş tutarı, "
    "ortalama ürün adedi ve ortalama indirim tutarı "
    "olmak üzere dört özellik kullanmaktadır."
)

st.subheader("Müşteri Bilgileri")

col1, col2 = st.columns(2)

with col1:
    order_count = st.number_input(
        "Toplam sipariş sayısı",
        min_value=1,
        value=3
    )

    avg_order_value = st.number_input(
        "Ortalama sipariş tutarı",
        min_value=0.0,
        value=1200.0
    )

with col2:
    avg_quantity = st.number_input(
        "Ortalama ürün adedi",
        min_value=0.0,
        value=3.0
    )

    avg_discount = st.number_input(
        "Ortalama indirim tutarı",
        min_value=0.0,
        value=50.0
    )

# Segment açıklamaları
segment_names = {
    0: "Düşük Harcama Yapan Müşteriler",
    1: "Yüksek Harcama ve İndirim Kullanan Müşteriler",
    2: "Sık Alışveriş Yapan Müşteriler",
    3: "İndirimden Bağımsız Yüksek Harcama Yapan Müşteriler"
}

segment_descriptions = {
    0: "Bu grup düşük ortalama sipariş tutarıyla öne çıkmaktadır.",
    1: "Bu grup yüksek ortalama sipariş tutarı ve yüksek indirim kullanımıyla öne çıkmaktadır.",
    2: "Bu grup diğer segmentlere göre daha sık alışveriş yapmaktadır.",
    3: "Bu grup yüksek ortalama sipariş tutarına rağmen düşük indirim kullanmaktadır."
}

if st.button("Müşteri Segmentini Tahmin Et", type="primary"):

    customer_data = pd.DataFrame([{
        "Order_Count": order_count,
        "Avg_Order_Value": avg_order_value,
        "Avg_Quantity": avg_quantity,
        "Avg_Discount": avg_discount
    }])[features]

    # Eğitimde kullanılan Winsorization sınırlarını uygula
    for col in features:
        lower = winsor_limits[col]["lower"]
        upper = winsor_limits[col]["upper"]

        customer_data[col] = customer_data[col].clip(
            lower=lower,
            upper=upper
        )

    # Eğitimde kullanılan scaler ile dönüştür
    scaled_data = scaler.transform(customer_data)

    # Segment tahmini
    prediction = int(model.predict(scaled_data)[0])

    st.success("Müşteri segmenti başarıyla belirlendi!")

    st.subheader(f"Segment {prediction}")
    st.title(segment_names[prediction])

    st.write(segment_descriptions[prediction])

    st.info(
        "Tahmin, müşterinin girdiği dört alışveriş özelliğinin "
        "eğitilmiş K-Means modeline uygulanmasıyla elde edilmiştir."
    )

st.divider()

st.caption(
    "Model: K-Means | Küme sayısı: 4 | "
    "Özellik ölçeklendirme: RobustScaler"
)
