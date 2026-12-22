import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

# Dosyaları Python kodunun bulunduğu klasörden oku.
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs("outputs", exist_ok=True)

def model_egit(veri, k):
    model = KMeans(n_clusters=k, random_state=221, n_init=20)
    model.fit(veri)
    return model

def profil_tablosu(veri, etiketler):
    gruplar = veri.groupby(etiketler + 1)
    tablo = gruplar.mean().round(1)
    tablo.index.name = "Küme"
    tablo.insert(0, "Müşteri", gruplar.size())
    return tablo

# 1. Veri setini oku. Sadece harcama sütunlarını kullan.
veri = pd.read_csv("Wholesale customers data.csv")
veri = veri.drop(columns=["Channel", "Region"])
veri.columns = ["Taze", "Süt", "Market", "Dondurulmuş", "Temizlik", "Şarküteri"]

print("Müşteri sayısı:", len(veri))

# 2. Harcamaları aynı ölçeğe getir.
olcekli_veri = StandardScaler().fit_transform(veri)

# 3. Farklı k değerlerini dene (Elbow ve Silhouette).
hatalar = []
skorlar = []

for k in range(1, 9):
    model = model_egit(olcekli_veri, k)
    hatalar.append(model.inertia_)

    if k > 1:
        skorlar.append(silhouette_score(olcekli_veri, model.labels_))

pd.DataFrame({
    "k": range(1, 9),
    "SSE": hatalar,
    "Silhouette": [None] + skorlar
}).to_csv("outputs/skorlar.csv", index=False)

# 4. Grafiklere göre k=2 seçildi. Silhouette skoru burada en yüksek.
kume_sayisi = 2
ham_model = model_egit(veri, kume_sayisi)
model = model_egit(olcekli_veri, kume_sayisi)

print("Ölçekleme öncesi:", round(silhouette_score(veri, ham_model.labels_), 3))
print("Ölçekleme sonrası:", round(silhouette_score(olcekli_veri, model.labels_), 3))

# 5. Küme ortalamalarını ve müşteri sayılarını hesapla.
profiller = profil_tablosu(veri, model.labels_)

# Market harcaması yüksek olan grubu ayrı adlandır.
profiller.insert(0, "Segment", "Daha düşük harcamalı alıcılar")
profiller.loc[profiller["Market"].idxmax(), "Segment"] = "Market ağırlıklı alıcılar"

print(profiller.to_string())
profiller.to_csv("outputs/profiller.csv", sep=";", decimal=",", encoding="utf-8-sig")

ham_profiller = profil_tablosu(veri, ham_model.labels_)
ham_profiller.to_csv("outputs/ham_profiller.csv", sep=";", decimal=",", encoding="utf-8-sig")

# 6. Elbow, Silhouette ve küme grafiklerini çiz.
plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.plot(range(1, 9), hatalar, marker="o")
plt.title("Elbow yöntemi")
plt.xlabel("Küme sayısı (k)")
plt.ylabel("Küme içi hata (SSE)")

plt.subplot(2, 2, 2)
plt.plot(range(2, 9), skorlar, marker="o")
plt.title("Silhouette skorları")
plt.xlabel("Küme sayısı (k)")
plt.ylabel("Silhouette skoru")

plt.subplot(2, 2, 3)
plt.scatter(veri["Taze"], veri["Market"], c=ham_model.labels_ + 1, cmap="coolwarm", alpha=0.7)
plt.title("Ölçekleme öncesi")
plt.xlabel("Taze ürün harcaması")
plt.ylabel("Market harcaması")
plt.colorbar(ticks=range(1, kume_sayisi + 1), label="Küme")

plt.subplot(2, 2, 4)
plt.scatter(veri["Taze"], veri["Market"], c=model.labels_ + 1, cmap="coolwarm", alpha=0.7)
plt.title("Ölçekleme sonrası")
plt.xlabel("Taze ürün harcaması")
plt.ylabel("Market harcaması")
plt.colorbar(ticks=range(1, kume_sayisi + 1), label="Küme")

plt.tight_layout()
plt.savefig("outputs/kumeler.png", dpi=150)

