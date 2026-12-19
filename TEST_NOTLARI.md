# Test Notları

**Öğrenci:** Azad Üresin (25015221058)

Test ortamı: Chrome, `python app.py` ile yerel sunucu (http://127.0.0.1:5000). Tüm testler elle yapılmıştır.

| No | Test girdisi | Beklenen sonuç | Gerçekleşen sonuç | Geçti/Kaldı | Ekran görüntüsü |
|---|---|---|---|---|---|
| T1 | Arama kutusuna `feyyaz` yazıldı | Yalnızca eşleşen kartlar görünür; sayaç bu sayıya eşit | Yalnızca "Feyyaz Uçar" kartı göründü, sayaç "1 sonuç" yazdı | Geçti | 02_arama.png |
| T2 | `  fEyYaZ ` yazıldı (karışık harf, başta ve sonda boşluk) | Aynı başlıklar eşleşir | Yine yalnızca "Feyyaz Uçar" kartı göründü, sayaç "1 sonuç" | Geçti | - |
| T3 | `xdda` yazıldı (hiçbir başlıkta olmayan ifade) | Sayaç 0 olur ve boş sonuç mesajı görünür | Sayaç "0 sonuç" oldu, "Aramanızla eşleşen içerik bulunamadı." mesajı göründü | Geçti | 03_bos_sonuc.png |
| T4 | Temizle'ye basıldı; sonra yalnızca boşluk yazıldı | Her iki durumda da tüm kartlar görünür | Temizle'den sonra tüm kartlar göründü; yalnızca boşluk yazıldığında da tüm kartlar göründü | Geçti | - |
| T5 | Her sayfadaki menü bağlantıları açıldı | Bağlantılar doğru sayfalara gider | Ana Sayfa, İçerikler, Ekle ve Hakkında bağlantıları doğru sayfaları açtı | Geçti | - |
| T6 | Ekran 390 px genişliğe getirildi; Tab ile gezildi | Yatay taşma olmaz; input ve düğmeye klavyeyle ulaşılır | Yatay taşma olmadı; menü, arama kutusu, Temizle düğmesi ve form alanlarına Tab ile ulaşıldı, odak çerçevesi görünüyordu | Geçti | 05_mobil_390px.png |
| T7 | Ekle formundan yeni kart kaydedilip sayfa yenilendi | Kart listede kalıcı olarak görünür | Başarı mesajı göründü; İçerikler sayfasında F5'ten sonra yeni kart listede kaldı | Geçti | 04a_ekle_formu.png, 04b_yeni_kart.png |
| T8 | Sunucu durdurulup yeniden başlatıldı | Önceki tüm kayıtlar SQLite'tan yeniden gelir | Sunucu yeniden başlatıldıktan sonra eklenen kart dahil tüm kayıtlar yerinde göründü | Geçti | - |
| T9 | Başlık boş bırakılıp form gönderildi | Kayıt oluşmaz; hata mesajı görünür | "Hata: Başlık boş olamaz." mesajı göründü, kayıt eklenmedi | Geçti | - |

**Sonuç:** T1–T9 testlerinin tamamı geçti.
