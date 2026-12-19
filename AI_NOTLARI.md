# Yapay Zekâ Kullanım Notları

**Öğrenci:** Azad Üresin (25015221058)

**Kullanılan araçlar:** Claude (claude.ai) ve GitHub Copilot (VS Code Chat).
Projenin ilk kod sürümü Claude ile üretildi. Copilot, kodu inceleme, kod açıklaması alma ve küçük bir CSS düzeltmesini uygulama için kullanıldı. Tüm tarihler aşağıda ilgili kayıtlarda yazılıdır.

---

## Prompt 1 (Claude: plan)
- **Tarih:** 19.12.2026
- **Araç:** Claude (claude.ai)
- **Amaç:** Şartnameyi anlamak ve projeyi adım adım Copilot ile yapabilmek için hazır promptlar almak.
- **Prompt (tam metin):** (Şartname PDF'i ekli olarak gönderildi)
```
kanka bunu vs code copilottan yapıcam teker teker aklımı karışmadan prompt verirmisin
```
- **Yanıt özeti:** Claude, şartnameye göre 8 adımlık bir prompt listesi (plan, veritabanı ve API, sayfalar, arama filtresi, ekle formu, CSS, hata ayıklama, README), her adım için commit mesajı ve teslim kontrol listesi verdi.
- **Karar:** Değiştirdim.
- **Gerekçe:** Promptları Copilot'a tek tek vermek yerine, kodun hazır bir sürümünü Claude'dan istemeye karar verdim (Prompt 2). Copilot'u daha sonra kodu incelemek ve açıklatmak için kullandım. Şartnamedeki dosya yapısını ve kabul ölçütlerini Claude'un listesinden aldım.

## Prompt 2 (Claude: ilk kod sürümü)
- **Tarih:** 19.12.2026
- **Araç:** Claude (claude.ai)
- **Amaç:** Flask + SQLite ile şartnameye uygun, çalışan bir proje iskeleti almak.
- **Prompt (tam metin):**
```
kanka bana iş bırakmasan olurmu
```
- **Yanıt özeti:** Claude; `app.py`, `schema.sql`, `seed.py`, `templates/` (base, index, icerikler, ekle, hakkinda), `static/` (style.css, script.js), `README.md` ve not dosyası şablonlarını içeren bir proje hazırladı. GET/POST API'sini, arama filtresini, ekle formunu ve boş başlık kontrolünü yazdı, Flask test istemcisiyle denedi ve zip olarak verdi.
- **Karar:** Kabul ettim.
- **Gerekçe:** Kod şartnamedeki sayfa, API ve arama kurallarını karşılıyordu. Kodu kendi bilgisayarımda çalıştırdım ve testlerde (T1–T9) çalıştığını gördüm. Konu seçimini kendim yaptım.

## Prompt 3 (Claude: konu değişikliği)
- **Tarih:** 19.12.2026
- **Araç:** Claude (claude.ai)
- **Amaç:** Siteyi, ilgi alanım olan Beşiktaş efsaneleri ve şampiyonlukları konusuna çevirmek.
- **Prompt (tam metin):**
```
kanka bjk efsanelerini şampiyonluklarını anlatan siteyi yaparmısın yine böyle
```
- **Yanıt özeti:** Claude, Beşiktaş'ın şampiyonluk sayısını ve efsane isimlerini web'de TFF ve haber kaynaklarından doğruladı. Siteyi "Kartal Efsaneleri" adıyla 14 kartlık (şampiyonluk dönemleri ve efsane isimleri) yeni bir veritabanı içeriğiyle yeniden hazırladı. Ana sayfa ve Hakkında metinlerini konuya uyarladı.
- **Karar:** Kabul ettim.
- **Gerekçe:** Konu benim ilgi alanıma uygun. Kartlardaki bilgiler (16 şampiyonluk, 1991-92 namağlup sezon vb.) TFF kayıtlarıyla uyumluydu. Hakkında sayfasındaki metni okuyup kabul ettim.

## Prompt 4 (Copilot: hata ve güvenlik incelemesi)
- **Tarih:** 19.12.2026
- **Araç:** GitHub Copilot (VS Code Chat, Ask modu)
- **Amaç:** `app.py`, `schema.sql`, `seed.py` ve `static/script.js` dosyalarında hata, eksik veya güvenlik sorunu olup olmadığını kontrol etmek.
- **Prompt (tam metin):**
```
Bu proje Flask ve SQLite ile yapılmış bir Beşiktaş efsaneleri ve şampiyonlukları sitesi. app.py, schema.sql, seed.py ve static/script.js dosyalarında hata, eksik veya güvenlik sorunu var mı? Dosyaları değiştirme, sadece listele.
```
- **Yanıt özeti:** Copilot, SQL injection ve XSS riskinin görünmediğini (parametreli sorgular, `textContent` kullanımı) belirtti. Eksik olarak şunları listeledi: `debug=True` açık olması, POST ucunda kimlik doğrulama olmaması, `seed.py`'nin veritabanını koşulsuz silmesi, SQLite hata yönetiminin ve girdi uzunluk sınırının olmaması, JSON gövdesi nesne değilse oluşabilecek hata, `script.js`'de `yanit.ok` kontrolünün olmaması.
- **Karar:** Hiçbir öneriyi uygulamadım, hepsini reddettim.
- **Gerekçe:** `debug=True` ve veritabanını silen `seed.py`, ders projesinin yerel çalışması için bilinçli tercihler. Kimlik doğrulama şartnamede zorunlu değil ("login zorunlu değildir"). Hata yönetimi, uzunluk sınırı ve JSON türü kontrolü bu proje boyutu için gereksiz karmaşıklık getirecekti ve testlerde bu sorunlarla karşılaşmadım. Bu konuları sonuç bölümünde geliştirme önerisi olarak yazdım.

## Prompt 5 (Copilot: event listener açıklaması)
- **Tarih:** 19.12.2026
- **Araç:** GitHub Copilot (VS Code Chat, Ask modu)
- **Amaç:** Arama kutusundaki event listener'ın ve `filtrele` fonksiyonunun ne yaptığını anlamak, kod açıklaması için kaynak olarak kullanmak.
- **Prompt (tam metin):**
```
static/script.js içindeki aramaInput.addEventListener("input", filtrele); satırı ne yapıyor? filtrele fonksiyonu nasıl çalışıyor? Öğrenci seviyesinde, sade Türkçe ile açıkla. Dosyayı değiştirme.
```
- **Yanıt özeti:** Copilot, `input` olayının kutuya her harf yazıldığında veya silindiğinde tetiklendiğini, `filtrele` fonksiyonunun parantezsiz verilmesinin nedenini (olay olunca çağrılsın diye) ve fonksiyonun adımlarını anlattı: sorguyu `normalize` ile temizleme, kartları tek tek dolaşma, başlıkta `includes` ile arama, kartı gizleme/gösterme, sonuç sayacını ve boş mesajı güncelleme.
- **Karar:** Kabul ettim.
- **Gerekçe:** Açıklama kodla uyumluydu, kodda değişiklik gerektirmedi. Anlattıklarını okuyup anladım ve kod açıklamamın temeli olarak kullandım.

## Prompt 6 (Copilot: filtreleme koşulu açıklaması)
- **Tarih:** 19.12.2026
- **Araç:** GitHub Copilot (VS Code Chat, Ask modu)
- **Amaç:** Filtreleme koşulunun ve `normalize` fonksiyonundaki `toLocaleLowerCase("tr")` kullanımının ne yaptığını anlamak.
- **Prompt (tam metin):**
```
static/script.js içindeki const gorunur = sorgu === "" || normalize(veri.baslik).includes(sorgu); satırı ne yapıyor? normalize fonksiyonunda toLocaleLowerCase("tr") neden kullanılmış? Sade Türkçe ile açıkla. Dosyayı değiştirme.
```
- **Yanıt özeti:** Copilot, satırın her kart için "görünmeli mi?" sorusuna evet/hayır cevabı verdiğini anlattı. Kutu boşsa tüm kartlar görünür, doluysa başlığın aranan metni içermesi gerekir; iki koşul `||` ile bağlı. `normalize` fonksiyonunun boşlukları `trim` ile sildiğini ve `toLocaleLowerCase("tr")` ile Türkçe kurallarına göre küçük harfe çevirdiğini, bunun `İ` ve `I` harfleri için önemli olduğunu açıkladı. Başlık `null` gelirse `normalize`'ın hata verebileceğini de not etti.
- **Karar:** Kabul ettim, kodu değiştirmedim.
- **Gerekçe:** Açıklama kodla uyumluydu ve Türkçe karakterli aramanın (T2) neden doğru çalıştığını gösterdi. `null` başlık uyarısını uygulamadım, çünkü veritabanında başlık `NOT NULL` ve API boş başlığı zaten reddediyor.

## Prompt 7 (Copilot: mobil ve erişilebilirlik incelemesi)
- **Tarih:** 19.12.2026
- **Araç:** GitHub Copilot (VS Code Chat, Ask modu)
- **Amaç:** Sitenin 390 px mobil görünümde yatay taşma ve erişilebilirlik (label, görünür odak, Tab ile gezinme) açısından kontrolü.
- **Prompt (tam metin):**
```
static/style.css ve templates klasöründeki dosyaları 390 px mobil genişlikte yatay taşma açısından incele. Erişilebilirlik (label, görünür odak, Tab ile gezinme) eksikleri var mı? Sadece öneri ver, dosyaları değiştirme.
```
- **Yanıt özeti:** Copilot, statik incelemeye göre belirgin bir yatay taşma nedeni görmediğini (`overflow-wrap`, `flex-wrap`, tek sütuna düşen kartlar), tüm form alanlarında görünür label ve `aria-current` kullanımının iyi olduğunu söyledi. Önerileri: sarı odak çizgisinin kontrastını artırmak, `aria-required` eklemek, "içeriğe atla" bağlantısı eklemek ve 390 px'i gerçek tarayıcıda test etmek.
- **Karar:** Kısmen kabul ettim, yalnızca odak çizgisi önerisini uyguladım.
- **Gerekçe:** Sarı odak çizgisi beyaz zeminde belirgin değildi ve rubrikte görünür odak koşulu var. `aria-required` ve "içeriğe atla" bağlantısını uygulamadım, çünkü form zaten JavaScript ile doğrulanıyor ve menü yalnızca 4 bağlantıdan oluşuyor. 390 px testini zaten T6'da gerçek tarayıcıda yaptım.

## Prompt 8 (Copilot: odak çizgisi düzeltmesi)
- **Tarih:** 19.12.2026
- **Araç:** GitHub Copilot (VS Code, Agent modu)
- **Amaç:** Prompt 7'de önerilen odak çizgisi kontrastı iyileştirmesini Copilot'a uygulatmak.
- **Prompt (tam metin):**
```
static/style.css dosyasında :focus-visible kuralının odak çizgisi rengi (#ffb703 sarı) beyaz arka planda yeterince belirgin değil. Şu değişikliği yap: a, button, input ve textarea için odak çizgisini koyu renk (#000, 3px, outline-offset 2px) yap. Mavi arka plana sahip menü bağlantıları (nav a) için odak çizgisini beyaz (#fff) yap. Sadece bu kuralı değiştir, başka hiçbir dosyaya veya kurala dokunma.
```
- **Yanıt özeti:** Copilot, `static/style.css` içinde genel öğeler için odak çizgisini siyah 3 px, menü bağlantıları için beyaz 3 px yaptığını, `outline-offset: 2px` değerini koruduğunu ve başka kurala veya dosyaya dokunmadığını bildirdi.
- **Karar:** Kabul ettim.
- **Gerekçe:** `style.css` dosyasında değişikliği kontrol ettim, yalnızca istenen kural değişmişti. Tab ile gezinirken menüde beyaz, diğer öğelerde siyah çerçeve görünüyor.

## Prompt 9 (Copilot: README ve API kontrolü)
- **Tarih:** 19.12.2026
- **Araç:** GitHub Copilot (VS Code Chat, Ask modu)
- **Amaç:** README, şema ve API uçlarının tutarlılığını ve README adımlarıyla projenin sıfırdan çalışıp çalışmayacağını kontrol etmek.
- **Prompt (tam metin):**
```
README.md, schema.sql ve API uçlarını kontrol et. README'deki adımlarla proje sıfırdan çalışır mı? Eksik veya yanlış bilgi var mı? Sadece öneri ver, dosyaları değiştirme.
```
- **Yanıt özeti:** Copilot, README adımlarıyla projenin çalışması gerektiğini ve şemanın README tablosuyla uyumlu olduğunu söyledi. Eksikler olarak şunları listeledi: POST hata mesajının açıklama boşken farklı olduğunun yazılmaması, `Content-Type` başlığı ve `bilgi` alanının isteğe bağlı olduğunun belirtilmemesi, `python -m pip` önerisi, uzunluk sınırı ve JSON nesnesi doğrulaması, şema doğrulaması.
- **Karar:** Kısmen kabul ettim.
- **Gerekçe:** README'nin POST bölümüne açıklama boşken dönen hata mesajını, `Content-Type: application/json` bilgisini ve `bilgi` alanının isteğe bağlı olduğunu ekledim, çünkü bunlar gerçek belge eksikleriydi. Diğer önerileri uygulamadım, çünkü proje boyutu için gereksizdi ve README adımları zaten çalışıyor. Copilot'un "`get_json` kullanılmadığı" iddiası yanlıştı, `app.py` içinde `request.get_json(silent=True)` kullanılıyor.

---

## Kod açıklamaları

### 1) Event listener, `static/script.js`
```js
aramaInput.addEventListener("input", filtrele);
```
**Açıklama:** Bu satır, arama kutusuna her harf yazıldığında ya da silindiğinde `filtrele` fonksiyonunun otomatik çalışmasını sağlıyor. `addEventListener` bir olayı dinliyor, buradaki olay `"input"`, yani kutunun içeriğinin değişmesi. Kullanıcı Enter'a basmak zorunda kalmıyor, yazdıkça sonuçlar anında güncelleniyor. `filtrele` fonksiyonu kutudaki yazıyı alıyor, kartları kontrol edip uymayanları gizliyor ve sonuç sayacını güncelliyor. `filtrele` yazılırken parantez kullanılmıyor, çünkü parantez koyarsam fonksiyon hemen çalışırdı; parantezsiz yazınca tarayıcı fonksiyonu olay olduğunda çağırıyor.

### 2) Arama filtreleme koşulu, `static/script.js`
```js
function normalize(metin) {
  return metin.trim().toLocaleLowerCase("tr");
}

const gorunur = sorgu === "" || normalize(veri.baslik).includes(sorgu);
```
**Açıklama:** `normalize` fonksiyonu bir yazının başındaki ve sonundaki boşlukları siliyor (`trim`) ve bütün harfleri küçük harfe çeviriyor. `"tr"` yazması Türkçe harfler için önemli, çünkü `İ` harfini `i`'ye, `I` harfini `ı`'ya doğru çeviriyor. Böylece `"FEYYAZ"`, `"  feyyaz "` ve `"Feyyaz"` aynı şekilde aranıyor.

`gorunur` satırı bir kartın ekranda kalıp kalmayacağına karar veriyor. İki durumda kart görünür kalıyor: ya arama kutusu boştur (`sorgu === ""`, o zaman bütün kartlar görünür) ya da kartın başlığı aranan yazıyı içeriyordur (`includes`). `||` işareti "veya" anlamına geliyor. Arama sadece başlığa (`veri.baslik`) bakıyor, açıklamaya bakmıyor; şartname de bunu istiyor.
