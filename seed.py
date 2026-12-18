"""data/site.db dosyasını sıfırdan üretir: python seed.py"""
import sqlite3
from pathlib import Path

BASE = Path(__file__).parent
DB_PATH = BASE / "data" / "site.db"

# (başlık, açıklama, bilgi)
KAYITLAR = [
    ("16 Şampiyonluk Listesi",
     "TFF kayıtlarına göre Beşiktaş'ın 16 lig şampiyonluğu vardır. İlk ikisi, 1959'da başlayan Süper Lig'den önceki Millî Küme sezonlarına aittir ve sonradan TFF Tahkim Kurulu kararıyla eklenmiştir.",
     "Sezonlar: 1956-57, 1957-58, 1959-60, 1965-66, 1966-67, 1981-82, 1985-86, 1989-90, 1990-91, 1991-92, 1994-95, 2002-03, 2008-09, 2015-16, 2016-17, 2020-21"),
    ("1956-57 ve 1957-58 Millî Küme Şampiyonlukları",
     "Süper Lig öncesi dönemde kazanılan iki şampiyonluktur. TFF Tahkim Kurulu kararıyla Beşiktaş'ın toplam şampiyonluk sayısına eklenmiş ve sayı 16'ya çıkmıştır.",
     "Tür: Millî Küme şampiyonluğu"),
    ("1959-60 İlk Süper Lig Şampiyonluğu",
     "Süper Lig'in başladığı yıllarda Beşiktaş, 1959-60 sezonunda ligin şampiyonu oldu. 1959'da başlayan ligin ilk şampiyonu Fenerbahçe'ydi, Beşiktaş ise bir sonraki sezon zirveye çıktı.",
     "Sezon: 1959-60"),
    ("1965-66 ve 1966-67 Şampiyonlukları",
     "Beşiktaş, 1960'ların ortasında üst üste iki sezon şampiyonluk yaşadı.",
     "Sezonlar: 1965-66, 1966-67"),
    ("1989-92 Üst Üste Üç Şampiyonluk",
     "Beşiktaş, 1989-90, 1990-91 ve 1991-92 sezonlarında üst üste üç kez şampiyon oldu. Bu dönemde takımın başında Gordon Milne vardı.",
     "Sezonlar: 1989-90, 1990-91, 1991-92"),
    ("1991-92 Namağlup Şampiyonluk",
     "Beşiktaş, 1991-92 sezonunda 30 maçta 23 galibiyet ve 7 beraberlik alarak hiç yenilmeden şampiyon oldu. Süper Lig tarihinin yenilgisiz tek şampiyonudur.",
     "Rekor: Süper Lig'in tek namağlup şampiyonu"),
    ("2015-16 ve 2016-17 Üst Üste Şampiyonluk",
     "Beşiktaş, 2015-16 ve 2016-17 sezonlarında arka arkaya şampiyon oldu. Bu, kulübün üst üste kazandığı son şampiyonluk serisidir.",
     "Sezonlar: 2015-16, 2016-17"),
    ("2020-21 Şampiyonluğu",
     "Beşiktaş'ın en son kazandığı lig şampiyonluğudur. Bu şampiyonlukla kulübün lig şampiyonluk sayısı 16 oldu.",
     "Sezon: 2020-21 (16. şampiyonluk)"),
    ("Feyyaz Uçar",
     "Beşiktaş'ın Süper Lig'deki en golcü ismidir. Siyah-beyazlı formayla ligde toplam 170 gol attı.",
     "Rekor: Kulübün lig tarihindeki en golcü oyuncusu (170 gol)"),
    ("Sergen Yalçın",
     "Hem futbolcu hem teknik adam olarak Beşiktaş'ta şampiyonluk yaşadı. Futbolcu olarak 1990-91, 1991-92, 1994-95 ve 2002-03 sezonlarında Süper Lig şampiyonu oldu.",
     "Rol: Futbolcu ve teknik direktör"),
    ("Gordon Milne",
     "1987-1993 arasında Beşiktaş'ın başında bulunan İngiliz teknik direktördür. Takıma üç şampiyonluk kazandırdı.",
     "Rol: Teknik direktör (1987-1993)"),
    ("Mario Gomez",
     "Almanyalı golcü, Beşiktaş'ın bir sezonda en çok gol atan yabancı oyuncusu rekorunu elinde tutuyor. Bu sezonda 28 gol attı.",
     "Rol: Forvet · Rekor: Sezonda 28 gol (yabancı oyuncu)"),
    ("Atiba Hutchinson",
     "2013-14 sezonunda Beşiktaş'a transfer oldu ve 9 sezon boyunca takımda kaldı. Süper Lig'de 265 maça çıkarak siyah-beyazlı formayı en fazla giyen yabancı futbolcu oldu.",
     "Rol: Orta saha · Rekor: 265 lig maçı (yabancı oyuncu)"),
    ("Rıza Çalımbay",
     "Beşiktaş tarihinde ligde iz bırakan oyunculardan biri olarak anılır.",
     "Rol: Futbolcu"),
]

def seed():
    DB_PATH.parent.mkdir(exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()
    con = sqlite3.connect(DB_PATH)
    con.executescript((BASE / "schema.sql").read_text(encoding="utf-8"))
    con.executemany("INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)", KAYITLAR)
    con.commit()
    con.close()
    print(f"{len(KAYITLAR)} kayıt eklendi: {DB_PATH}")

if __name__ == "__main__":
    seed()
