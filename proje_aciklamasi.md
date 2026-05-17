# Veri Madenciliği Projesi

Bu proje, hava kirliliği ile yaşam süresi arasındaki ilişkiyi inceleyen bir veri madenciliği projesidir.

## Proje Sorusu

"Bir ülkede PM2.5 hava kirliliği arttıkça yaşam süresi düşer mi?"

Bu soru hem gerçek hayatla bağlantılıdır hem de grafik üzerinde incelenebilir. Çünkü hava kirliliğinin insan sağlığı üzerinde olumsuz etkileri olduğu bilinmektedir. Bu nedenle PM2.5 değeri ile yaşam süresi arasında negatif yönlü bir ilişki olup olmadığı araştırılacaktır.

---

## Kullanılan Veri Setleri

### 1. PM2.5 Air Pollution Verisi

Kaynak: World Bank - World Development Indicators

Link:https://data.worldbank.org/indicator/EN.ATM.PM25.MC.M3

Bu veri seti, ülkelerdeki yıllık ortalama PM2.5 hava kirliliği seviyesini göstermektedir.

---

### 2. Life Expectancy Verisi

Kaynak: World Bank - World Development Indicators

Link:https://data.worldbank.org/indicator/SP.DYN.LE00.IN

Bu veri seti, ülkelerde doğan insanların ortalama yaşam süresini göstermektedir.

---

## İndirme Mantığı

- World Bank veri sayfasına girilir.
- "CSV" indir seçeneği kullanılır.
- ZIP dosyası çıkarılır.
- Gerekli CSV dosyaları `data` klasörüne konur.

---

## Projenin Mantığı

- İki değişken arasındaki ilişki doğrudan açıklanabilir.
- PM2.5, havadaki çok küçük zararlı parçacıkları ifade eder.
- Bu parçacıklar insan sağlığını olumsuz etkileyebilir.
- Uzun süre yüksek hava kirliliğine maruz kalan toplumlarda solunum ve kalp hastalıkları daha sık görülebilir.
- Bu nedenle PM2.5 hava kirliliği arttıkça yaşam süresinin azalması beklenmektedir.
- Bu projede iki veri seti karşılaştırılarak aralarındaki ilişki incelenecektir.

---

## Proje Klasör Yapısı

```text
ezgi_fazli_proje/
|
|-- data/
|   |-- pm25.csv
|   |-- life_expectancy.csv
|
|-- proje.py
|-- proje_aciklamasi.md
```

---
## Kodun Yaptığı İşler

1. `pandas`, `numpy` ve `matplotlib` kütüphaneleri projeye dahil edilmiştir.
2. PM2.5 hava kirliliği verisi `pm25.csv` dosyasından okunmuştur.
3. Yaşam süresi verisi `life_expectancy.csv` dosyasından okunmuştur.
4. İki veri setinden sadece `Country Name`, `Country Code` ve `2020` yılı sütunları alınmıştır.
5. `2020` sütunlarının isimleri daha anlaşılır olması için değiştirilmiştir:
   - PM2.5 verisi için `PM25`
   - Yaşam süresi verisi için `Life Expectancy`
6. İki veri seti ülke adı ve ülke koduna göre birleştirilmiştir.
7. Eksik veri içeren satırlar temizlenmiştir.
8. PM2.5 ile yaşam süresi arasındaki korelasyon hesaplanmıştır.
9. PM2.5 ve yaşam süresi arasındaki ilişki saçılım grafiği ile gösterilmiştir.

---

## Beklenen Yorum

Bu projede PM2.5 hava kirliliği ile yaşam süresi arasındaki ilişki incelenmiştir.

2020 yılı verilerine göre korelasyon değeri yaklaşık `-0.52` çıkmıştır. Bu değer, PM2.5 hava kirliliği ile yaşam süresi arasında orta düzeyde negatif yönlü bir ilişki olduğunu göstermektedir.

Yani PM2.5 değeri arttıkça ülkelerdeki ortalama yaşam süresi genel olarak düşme eğilimi göstermektedir.

Grafikte de bu ilişki görülebilmektedir. Düşük PM2.5 değerlerine sahip ülkelerde yaşam süresi genellikle daha yüksekken, PM2.5 değeri yüksek olan ülkelerde yaşam süresi daha düşük olabilmektedir.

Ancak bu sonuç doğrudan nedensellik anlamına gelmez. Yaşam süresini etkileyen birçok farklı faktör vardır. Sağlık sistemi, ekonomik durum, eğitim seviyesi, beslenme, savaşlar ve kamu politikaları da yaşam süresi üzerinde etkili olabilir.

Bu nedenle proje sonucunda şu yorum yapılabilir:

"PM2.5 hava kirliliği arttıkça yaşam süresi genel olarak azalma eğilimi göstermektedir. Ancak bu ilişki korelasyon düzeyindedir; tek başına hava kirliliğinin yaşam süresini belirlediği söylenemez."