import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# CSV dosyalarını okuma
pm25 = pd.read_csv("data/pm25.csv", skiprows=4)
life = pd.read_csv("data/life_expectancy.csv", skiprows=4)

# Sadece gerekli sütunları alma
pm25_2020 = pm25[["Country Name", "Country Code", "2020"]]
life_2020 = life[["Country Name", "Country Code", "2020"]]

# Sütun isimlerini değiştirme
pm25_2020.columns = ["Country Name", "Country Code", "PM25"]
life_2020.columns = ["Country Name", "Country Code", "Life Expectancy"]

# İlk 5 satırı gösterme
print("PM2.5 2020 verisi:")
print(pm25_2020.head())

print("\nYaşam süresi 2020 verisi:")
print(life_2020.head())

# Veri setlerini birleştirme
merged = pd.merge(
    pm25_2020,
    life_2020,
    on=["Country Name", "Country Code"]
)

# Eksik verileri silme
merged = merged.dropna()

# İlk 10 satırı gösterme
print("\nBirleştirilmiş veri:")
print(merged.head(10))

# Korelasyon hesaplama
correlation = merged["PM25"].corr(merged["Life Expectancy"])

print("\nKorelasyon:")
print(correlation)

# Saçılım grafiği oluşturma
plt.figure(figsize=(10,6))

plt.scatter(
    merged["PM25"],
    merged["Life Expectancy"]
)

# Başlık ve eksen isimleri
plt.title("PM2.5 ve Yaşam Süresi İlişkisi (2020)")
plt.xlabel("PM2.5")
plt.ylabel("Life Expectancy")

# Izgara
plt.grid(True)

plt.savefig("pm25_yasam_suresi_grafik.png", dpi=300, bbox_inches="tight")
# Grafiği gösterme
plt.show()