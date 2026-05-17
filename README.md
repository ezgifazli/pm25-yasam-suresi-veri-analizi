# PM2.5 Hava Kirliliği ve Yaşam Süresi Analizi

Bu proje, ülkelerdeki PM2.5 hava kirliliği ile ortalama yaşam süresi arasındaki ilişkiyi inceleyen bir veri analizi projesidir.

## Proje Sorusu

> PM2.5 hava kirliliği arttıkça yaşam süresi düşer mi?

Bu proje kapsamında Dünya Bankası verileri kullanılarak ülkelerin hava kirliliği seviyeleri ile yaşam süreleri karşılaştırılmıştır.

---

## Kullanılan Teknolojiler

- Python
- Pandas
- NumPy
- Matplotlib
- Git
- GitHub

---

## Kullanılan Veri Setleri

### PM2.5 Hava Kirliliği Verisi

Kaynak:
https://data.worldbank.org/indicator/EN.ATM.PM25.MC.M3

### Yaşam Süresi Verisi

Kaynak:
https://data.worldbank.org/indicator/SP.DYN.LE00.IN

---

## Proje Adımları

- CSV veri setlerini okuma
- Veri temizleme
- Gerekli sütunları seçme
- Veri setlerini birleştirme (`merge`)
- Eksik verileri temizleme
- Korelasyon hesaplama
- Veri görselleştirme

---

## Korelasyon Sonucu

2020 yılı verilerine göre hesaplanan korelasyon değeri:

```python
-0.52
```

Bu değer, PM2.5 hava kirliliği ile yaşam süresi arasında orta seviyede negatif yönlü bir ilişki olduğunu göstermektedir.

Yani hava kirliliği arttıkça yaşam süresi genel olarak düşme eğilimindedir.

---

## Grafik

Aşağıdaki grafik PM2.5 ile yaşam süresi arasındaki ilişkiyi göstermektedir.

![PM2.5 Grafik](pm25_yasam_suresi_grafik.png)

---

## Örnek Grafik Yorumu

- Düşük PM2.5 seviyelerine sahip ülkelerde yaşam süresi genellikle daha yüksektir.
- Yüksek PM2.5 seviyelerine sahip ülkelerde yaşam süresi düşme eğilimi göstermektedir.
- Grafik genel olarak negatif yönlü bir ilişki göstermektedir.

---

## Proje Dosya Yapısı

```text
ezgi_fazli_proje/
|
|-- data/
|   |-- pm25.csv
|   |-- life_expectancy.csv
|
|-- proje.py
|-- README.md
|-- proje_aciklamasi.md
```

---

## Not

Bu projede elde edilen sonuçlar korelasyon göstermektedir. Korelasyon doğrudan nedensellik anlamına gelmez. Yaşam süresini etkileyen sağlık sistemi, ekonomi, eğitim ve beslenme gibi farklı faktörler de bulunmaktadır.