# NOTLAR

1. İlk denemede UCI veri seti ağ kısıtlaması nedeniyle indirilemediği için kod geçici sentetik veriyle test edildi.
2. Ağ erişimi açılınca gerçek Wholesale Customers CSV dosyası indirildi ve 440 müşteriyle analiz yeniden çalıştırıldı.
3. İlk üç kümeli sonuçta kümelerden birinde yalnızca üç müşteri kaldığı ve Silhouette skorunun daha düşük olduğu görüldü.
4. Elbow grafiği ve Silhouette skorları yeniden incelendi, iki küme en yüksek Silhouette skorunu verdiği için k=2 seçildi.
5. Ham harcamalarla standartlaştırılmış harcamaların sonuçları karşılaştırıldı ve ölçeklemenin küme dağılımını değiştirdiği görüldü.
6. Başlangıçtaki karmaşık kod sadeleştirildi. Model eğitimi ve profil hesaplama iki kısa fonksiyona ayrıldı.
7. Sonuçların sadece terminalde kalmaması için tablo ve grafikler outputs klasörüne kaydedildi.
8. Projenin hazırlanmasında yapay zekâ desteği kullanıldı. Sunum için fonksiyonların ne yaptığı ve model parametrelerinin nasıl değiştirildiği ayrıca çalışılmalıdır.
