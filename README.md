# Kartal Efsaneleri

BPR201 Final Projesi: Flask + SQLite ile yapılmış, Beşiktaş'ın efsanelerini ve şampiyonluklarını anlatan kişisel web sitesi.
Ziyaretçiler içerikleri başlığa göre arayabilir ve yeni içerik ekleyebilir.

GitHub: "https://github.com/galaxx1903/BesiktasEfsaneleri.git"

## Kurulum ve çalıştırma

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    |  Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
python seed.py      # data/site.db dosyasını sıfırdan üretir
python app.py       # http://127.0.0.1:5000
```

Veritabanı repoda tutulmaz; `seed.py` ile sıfırdan üretilir. (`app.py`, `data/site.db` yoksa otomatik olarak seed çalıştırır.)
Dikkat: `seed.py` mevcut veritabanını silip yeniden oluşturur.

## Veritabanı şeması (schema.sql)

| Sütun | Tür | Açıklama |
|---|---|---|
| id | INTEGER PK AUTOINCREMENT | Kayıt numarası |
| baslik | TEXT NOT NULL | Başlık |
| aciklama | TEXT NOT NULL | Açıklama |
| bilgi | TEXT | Konuya özgü bilgi (rol, sezon, rekor) |
| olusturma | TEXT DEFAULT CURRENT_TIMESTAMP | Oluşturma zamanı |

## API

### GET /api/icerikler
Tüm kayıtları JSON dizisi olarak döndürür.
```json
[{"id": 1, "baslik": "Feyyaz Uçar", "aciklama": "...", "bilgi": "Rol: Futbolcu", "olusturma": "2026-12-18 10:00:00"}]
```

### POST /api/icerikler
`Content-Type: application/json` başlığıyla gönderilir. İstek gövdesi bir JSON nesnesidir: `{"baslik": "...", "aciklama": "...", "bilgi": "..."}` (`bilgi` isteğe bağlıdır).
- Başarılı: `201` ve oluşturulan kayıt
- Başlık boşsa: `400` ve `{"hata": "Başlık boş olamaz."}`
- Açıklama boşsa: `400` ve `{"hata": "Açıklama boş olamaz."}`

## Sayfalar
Ana Sayfa (`/`), İçerikler (`/icerikler`), Ekle (`/ekle`), Hakkında (`/hakkinda`)
