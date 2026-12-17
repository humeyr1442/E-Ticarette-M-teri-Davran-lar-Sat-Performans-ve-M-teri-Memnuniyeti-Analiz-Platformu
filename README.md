# E-Ticarette Müşteri Davranışları, Satış Performansı ve Müşteri Memnuniyeti Analiz Platformu

## 📌 Proje Hakkında

Bu proje, e-ticaret işletmelerinin satış performansını, müşteri davranışlarını ve müşteri memnuniyetini analiz etmek amacıyla geliştirilmiştir.

Proje kapsamında ham veri setleri dbt kullanılarak dönüştürülmüş, analizlere uygun veri modelleri oluşturulmuş ve sonuçlar Power BI üzerinden görselleştirilmiştir. Ayrıca Python ve makine öğrenmesi algoritmaları kullanılarak müşteri segmentasyonu gerçekleştirilmiş ve tahmin sonuçlarını kullanıcıya sunan Streamlit uygulaması geliştirilmiştir.

## 🎯 Projenin Amaçları

- E-ticaret satış performansını analiz etmek.
- Müşteri davranışlarını ve satın alma eğilimlerini incelemek.
- Müşteri memnuniyetini değerlendirmek.
- Ham verileri analiz edilebilir veri modellerine dönüştürmek.
- Müşterileri alışveriş davranışlarına göre segmentlere ayırmak.
- Makine öğrenmesi ile müşteri segmenti tahmini gerçekleştirmek.
- Power BI dashboard'u ve Streamlit uygulamasıyla analiz sonuçlarını sunmak.

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Python | Veri analizi ve makine öğrenmesi |
| Pandas | Veri işleme |
| Scikit-learn | Kümeleme algoritmaları |
| Joblib | Eğitilmiş modelin kaydedilmesi |
| Streamlit | Etkileşimli tahmin uygulaması |
| dbt Core | Veri dönüşümü ve modelleme |
| DuckDB | Analitik veri tabanı |
| SQL | Veri sorgulama ve analiz |
| Power BI | Dashboard ve görselleştirme |
| Git & GitHub | Versiyon kontrolü |

## 📊 Veri Setleri

Projede e-ticaret müşteri davranışları ve satış verileri kullanılmaktadır.

Veri setleri müşteri bilgileri, satın alma davranışları, ürün tercihleri, ödeme yöntemleri ve müşteri etkileşimlerine ilişkin alanları içermektedir.

İkinci veri seti 17.049 sipariş ve 5.000 farklı müşteri kaydı içermektedir.

## 🏗️ Veri Dönüşüm Mimarisi

Proje, dbt ile yapılandırılmış bir veri dönüşüm sürecine sahiptir.

```text
Ham Veri Setleri
       |
       v
     DuckDB
       |
       v
 Staging Katmanı
       |
       v
   Mart Katmanı
       |
       +-- mart_customers
       +-- mart_sales
       +-- mart_satisfaction
       |
       v
    Power BI
       |
       v
 Analiz Dashboard'u
```

### Staging Katmanı

- `stg_ecommerce_customers`: İlk veri setinin hazırlanması.
- `stg_ecommerce_customers_v2`: İkinci veri setinin hazırlanması.

### Mart Katmanı

| Model | Açıklama |
|---|---|
| `mart_customers` | Müşteri odaklı analizler |
| `mart_sales` | Satış performansı analizleri |
| `mart_satisfaction` | Müşteri memnuniyeti analizleri |

## 📈 Power BI Dashboard

Proje kapsamında üç analiz sayfasından oluşan Power BI dashboard'u geliştirilmiştir:

- Satış Analizi
- Müşteri Davranışları Analizi
- Ürün Performansı Analizi

Power BI dosyası:

`E_Ticaret_Satis_Analiz_Dashboard.pbix`

## 🤖 Makine Öğrenmesi ve Müşteri Segmentasyonu

Müşterilerin alışveriş davranışlarını incelemek amacıyla kümeleme tabanlı bir makine öğrenmesi çalışması gerçekleştirilmiştir.

### Modelleme Süreci

İlk olarak 17.049 sipariş kaydı müşteri bazında birleştirilmiş ve 5.000 müşteriden oluşan analiz tablosu hazırlanmıştır.

Modelde kullanılan başlıca değişkenler:

- Sipariş sayısı
- Toplam harcama
- Ortalama sipariş tutarı
- Ortalama ürün adedi
- Ortalama indirim tutarı
- Ortalama müşteri memnuniyeti
- Ortalama teslimat süresi
- Ortalama oturum süresi
- Görüntülenen sayfa sayısı
- Alışveriş yapılan kategori sayısı
- Kullanılan ödeme yöntemi sayısı

### Karşılaştırılan Algoritmalar

- K-Means
- Agglomerative Clustering

Modeller Silhouette Score ve Davies-Bouldin Score ölçütleriyle karşılaştırılmıştır.

| Model | Silhouette Score | Davies-Bouldin Score |
|---|---:|---:|
| K-Means | 0.146028 | 2.114883 |
| Agglomerative Clustering | 0.164014 | 1.793414 |

Karşılaştırmada Agglomerative Clustering daha iyi değerlendirme skorları elde etmiştir. Yeni müşteri verilerine segment ataması yapabilen uygulamada ise K-Means modeli kullanılmıştır.

### Müşteri Segmentleri

K-Means algoritması ile dört müşteri segmenti oluşturulmuştur.

| Segment | Müşteri Sayısı | Segment Açıklaması |
|---|---:|---|
| 0 | 1.629 | Düşük harcama yapan müşteriler |
| 1 | 1.483 | Sık alışveriş yapan müşteriler |
| 2 | 1.572 | Orta düzey harcama yapan müşteriler |
| 3 | 316 | Yüksek harcama yapan müşteriler |

Kümeleme sonuçları `model/customer_segments_result.csv` dosyasında bulunmaktadır.

## 🖥️ Streamlit Uygulaması

Makine öğrenmesi modelinin kullanıcı tarafından kullanılabilmesi amacıyla Streamlit tabanlı bir uygulama geliştirilmiştir.

Uygulamada kullanıcıdan müşteri alışveriş bilgileri alınmakta ve eğitilmiş K-Means modeli kullanılarak müşterinin ait olduğu segment tahmin edilmektedir.

Uygulama dosyası:

`model/app.py`

Model dosyası:

`model/customer_segmentation_model.joblib`

### Uygulamayı Çalıştırma

Gerekli Python kütüphanelerini yüklemek için:

```bash
py -3.13 -m pip install -r requirements.txt
```

Proje ana klasöründeyken uygulamayı çalıştırmak için:

```bash
py -3.13 -m streamlit run model/app.py
```

Uygulama yerel tarayıcıda açılır.

## 🧪 Veri Kalitesi ve Testler

Proje kapsamında dbt kullanılarak beş veri kalitesi testi uygulanmıştır.

| Kontrol Edilen Alan | Test | Amaç |
|---|---|---|
| customer_id | unique | Müşteri kimliklerinin benzersiz olması |
| customer_id | not_null | Müşteri kimliğinin boş olmaması |
| Payment_Method | not_null | Ödeme yönteminin boş olmaması |
| Product_Category | not_null | Ürün kategorisinin boş olmaması |
| Unit_Price | not_null | Birim fiyatın boş olmaması |

**Test sonuçları:**
- PASS: 5
- WARN: 0
- ERROR: 0

## 🚀 dbt Projesinin Çalıştırılması

### Gereksinimler

- Python 3.13
- dbt Core
- dbt-duckdb
- Git

### 1. Projeyi klonlama

```bash
git clone https://github.com/humeyr1442/E-Ticarette-M-teri-Davran-lar-Sat-Performans-ve-M-teri-Memnuniyeti-Analiz-Platformu.git
```

### 2. Proje klasörüne geçiş

```bash
cd E-Ticarette-M-teri-Davran-lar-Sat-Performans-ve-M-teri-Memnuniyeti-Analiz-Platformu
```

### 3. dbt bağlantısını kontrol etme

```bash
py -3.13 -m dbt.cli.main debug
```

### 4. Veri setlerini yükleme

```bash
py -3.13 -m dbt.cli.main seed
```

### 5. Veri modellerini çalıştırma

```bash
py -3.13 -m dbt.cli.main run
```

### 6. Testleri çalıştırma

```bash
py -3.13 -m dbt.cli.main test
```

### 7. Tüm süreci çalıştırma

```bash
py -3.13 -m dbt.cli.main build
```

## 📁 Proje Dosya Yapısı

```text
├── analyses/
├── docs/
│   └── veri_sozlugu.md
├── macros/
├── model/
│   ├── app.py
│   ├── train_model.py
│   ├── analyze_segments.py
│   ├── customer_segmentation_model.joblib
│   ├── customer_segments_result.csv
│   ├── segment_profiles.csv
│   └── segment_distribution.png
├── models/
│   ├── marts/
│   ├── staging/
│   └── schema.yml
├── notebooks/
├── seeds/
├── snapshots/
├── tests/
├── requirements.txt
├── E_Ticaret_Satis_Analiz_Dashboard.pbix
├── mart_customers.csv
├── mart_sales.csv
├── mart_satisfaction.csv
├── dbt_project.yml
├── .gitignore
└── README.md
```

## 👥 Proje Ekibi

Bu proje, Yönetim Bilişim Sistemleri kapsamında İş Zekâsı ve Veri Madenciliği dersi bünyesinde veri analitiği, veri modelleme, iş zekâsı ve makine öğrenmesi alanlarında uygulamalı çalışma amacıyla geliştirilmiştir.

## 📌 Proje Durumu

Projenin veri dönüşüm modelleri, veri kalitesi testleri, Power BI dashboard'u ve müşteri segmentasyonu çalışmaları tamamlanmıştır.

Streamlit uygulaması yerel ortamda çalıştırılmış ve örnek müşteri segmenti tahmini başarıyla gerçekleştirilmiştir. Projenin herkese açık uygulama yayını ve diğer teslim hazırlıkları geliştirme sürecindedir.

## 📄 Lisans ve Veri Kaynakları

Projede kullanılan veri setleri analiz ve eğitim amacıyla kullanılmaktadır. Veri kaynaklarının kullanım koşulları ilgili veri seti dokümantasyonlarına tabidir.