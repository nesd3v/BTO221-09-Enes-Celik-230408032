# BTO 221 – Müşteri Segmentasyonu
**Enes Çelik | Proje 9**

## 1. Projenin amacı

Müşterileri yıllık harcamalarına göre K-Means yöntemiyle gruplandırmak ve her müşteri grubuna uygun bir pazarlama önerisi oluşturmak.

UCI Wholesale Customers veri setinde 440 müşteri var. Analizde taze ürün, süt, market, dondurulmuş ürün, temizlik ve şarküteri harcamaları kullanıldı. Channel ve Region sütunları kategori kodu olduğu için çıkarıldı.

[Veri setinin kaynağı (UCI)](https://archive.ics.uci.edu/dataset/292/wholesale+customers) | Erişim: 22.12.2026. Lisans: CC BY 4.0.

## 2. Küme sayısının seçimi

Elbow grafiğinde k arttıkça küme içi hata azalıyor. En büyük düşüş 1 kümeden 2 kümeye geçerken görülüyor. Sonraki düşüşler daha küçük ve grafikte tek bir kesin dirsek görülmüyor. Bu nedenle Silhouette skorları da incelendi.

| Küme sayısı | Silhouette skoru (ölçekli veri) |
|---|---:|
| 2 | 0,578 |
| 3 | 0,542 |
| 4 | 0,348 |
| 5 | 0,368 |
| 6 | 0,376 |
| 7 | 0,303 |
| 8 | 0,289 |

En yüksek Silhouette skoru k=2 için elde edildi. Elbow grafiğindeki ilk belirgin düşüş de dikkate alınarak iki küme seçildi.

## 3. Segment profilleri

Tabloda müşterilerin orijinal para birimindeki yıllık ortalama harcamaları gösteriliyor.

| Segment | Müşteri | Taze | Süt | Market | Dondurulmuş | Temizlik | Şarküteri |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 - Daha düşük harcamalı alıcılar | 394 | 11972,3 | 4089,7 | 5588,1 | 2890,6 | 1762,0 | 1247,9 |
| 2 - Market ağırlıklı alıcılar | 46 | 12240,5 | 20413,3 | 28192,7 | 4625,4 | 12470,6 | 3897,0 |

### Pazarlama önerileri

- Küme 1 – Diğer gruba göre özellikle market, süt ve temizlik harcamaları düşük. Küçük siparişlerde kullanılabilecek indirim kuponları ile sipariş sıklığı artırılabilir.
- Küme 2 – Market, süt ve temizlik harcamaları yüksek. Bu müşterilere toplu alım indirimi uygulanabilir.

## 4. Bonus – Ölçekleme karşılaştırması

| Ölçüm | Ölçekleme öncesi | Ölçekleme sonrası |
|---|---:|---:|
| Silhouette | 0,512 | 0,578 |
| Küme 1 müşteri sayısı | 65 | 394 |
| Küme 2 müşteri sayısı | 375 | 46 |

Ölçeklemeden önce taze ürün harcamaları daha fazla etkiliyor. Örneğin ilk ham kümenin taze ürün harcaması ortalaması 35401,4 iken diğer kümede 7944,1. StandardScaler uygulandıktan sonra süt, market ve temizlik harcamaları da küme ayrımında daha etkili oluyor. StandardScaler her harcama sütununu ortalaması 0 ve standart sapması 1 olacak şekilde dönüştürüyor. Böylece büyük sayısal değişkenliğe sahip sütunların tek başına uzaklığı belirlemesi azalıyor.

Silhouette skoru her modelin çalıştığı veri üzerinde hesaplandı. Küme numaraları modelin verdiği etiketlerdir. İki modelde aynı numara aynı müşteri grubunu ifade etmeyebilir.

![Elbow, Silhouette ve küme grafikleri](outputs/kumeler.png)

Küme grafikleri iki harcama sütununu gösterir. Model, altı harcama sütununun tamamıyla eğitildi.

## 5. Çalıştırma

Proje klasöründe terminal açıp aşağıdaki komutları çalıştırmak yeterli.

```
python -m pip install -r requirements.txt
python analiz.py
```

Kod, grafik ve CSV dosyalarını outputs klasörüne kaydeder.

## 6. Kodun kısa açıklaması

- `pd.read_csv()` ile Excel'de de açılabilen CSV verisini okuyoruz.
- `drop()` ile analizde kullanılmayacak iki sütunu çıkarıyoruz.
- `StandardScaler()` ile harcamaların ölçeğini dengeliyoruz.
- `for k in range(1, 9)` ile 1'den 8'e kadar farklı küme sayılarını deniyoruz.
- `KMeans.fit()` müşterileri benzer harcamalarına göre gruplandırıyor. Merkezlere en yakın noktaları atayıp merkezleri güncelliyor.
- `inertia_` müşterilerin kendi küme merkezlerine olan kareli uzaklıklarının toplamı. Elbow grafiğinde kullanıyoruz.
- `silhouette_score()` kümelerin ne kadar iyi ayrıldığını ölçüyor. -1 ile 1 arasındadır, 1'e yaklaştıkça ayrışma artar. Tek küme için hesaplanamaz.
- `random_state=221` aynı veriyle tekrar çalıştırırken sonucu tekrarlanabilir kılıyor. `n_init=20` farklı başlangıç merkezleriyle 20 deneme yapıp en düşük hatalı sonucu seçiyor.
- `labels_` her müşterinin küme numarası. 0'dan başladığı için tabloda 1 ekliyoruz.
- `groupby().mean()` her kümedeki müşterilerin orijinal harcama ortalamalarını, `size()` müşteri sayısını buluyor.
- `plt.plot()` Elbow ve Silhouette çizgilerini, `plt.scatter()` müşteri noktalarını çiziyor.


## 7. Sınırlılıklar

- Veri seti 440 toptan satış müşterisiyle sınırlı. Sonuçlar başka sektörlere doğrudan genellenemez.
- K-Means uzaklığa dayalı olduğu için uç değerlerden etkilenebilir. Bu projede uç değerler kaldırılmadı.
- Yalnızca yıllık harcama tutarları kullanıldı. Alışveriş sıklığı veya müşteri memnuniyeti bilinmiyor.
- Pazarlama önerilerinin gerçek satışlar üzerindeki etkisi test edilmedi.

## 8. Akış şeması

![Akış şeması](docs/akis_semasi.png)

## 9. Kod fonksiyonları ve canlı değişiklik

- model_egit(veri, k): k sayısına göre K-Means modelini eğitir ve döndürür.
- profil_tablosu(veri, etiketler): her kümenin ortalama harcamalarını ve müşteri sayısını hesaplar.
- kume_sayisi = 2 satırındaki 2 değerini 3 yaparak modelin küme sayısı canlı olarak değiştirilebilir. CSV ve grafikler tekrar oluşur. Rapor 2 kümeli asıl sonuçları anlatır.

Deneme süreci [NOTLAR.md](NOTLAR.md) dosyasında yer alıyor.

## 10. Sunum

[Sunum dosyası](sunum.pptx) son slaytında çalışan programın tam ekran görüntüsü bulunuyor.
