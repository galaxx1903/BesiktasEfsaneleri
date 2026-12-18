import sqlite3
from pathlib import Path
from flask import Flask, jsonify, render_template, request

BASE = Path(__file__).parent
DB_PATH = BASE / "data" / "site.db"

SITE_ADI = "Kartal Efsaneleri"
HEDEF_KITLE = "Beşiktaş tarihini, efsane isimlerini ve şampiyonluklarını öğrenmek isteyen genç taraftarlar"

app = Flask(__name__)
app.config["JSON_AS_ASCII"] = False


def get_db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def ensure_db():
    if not DB_PATH.exists():
        import seed
        seed.seed()


@app.context_processor
def ortak():
    return {"site_adi": SITE_ADI, "hedef_kitle": HEDEF_KITLE}


@app.route("/")
def index():
    con = get_db()
    sayi = con.execute("SELECT COUNT(*) FROM icerik").fetchone()[0]
    con.close()
    return render_template("index.html", sayi=sayi, aktif="index")


@app.route("/icerikler")
def icerikler():
    return render_template("icerikler.html", aktif="icerikler")


@app.route("/ekle")
def ekle():
    return render_template("ekle.html", aktif="ekle")


@app.route("/hakkinda")
def hakkinda():
    return render_template("hakkinda.html", aktif="hakkinda")


@app.route("/api/icerikler", methods=["GET"])
def api_liste():
    con = get_db()
    satirlar = con.execute(
        "SELECT id, baslik, aciklama, bilgi, olusturma FROM icerik ORDER BY id"
    ).fetchall()
    con.close()
    return jsonify([dict(s) for s in satirlar])


@app.route("/api/icerikler", methods=["POST"])
def api_ekle():
    veri = request.get_json(silent=True) or {}
    baslik = str(veri.get("baslik") or "").strip()
    aciklama = str(veri.get("aciklama") or "").strip()
    bilgi = str(veri.get("bilgi") or "").strip()
    if not baslik:
        return jsonify({"hata": "Başlık boş olamaz."}), 400
    if not aciklama:
        return jsonify({"hata": "Açıklama boş olamaz."}), 400
    con = get_db()
    cur = con.execute(
        "INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)",
        (baslik, aciklama, bilgi or None),
    )
    con.commit()
    yeni = con.execute("SELECT * FROM icerik WHERE id = ?", (cur.lastrowid,)).fetchone()
    con.close()
    return jsonify(dict(yeni)), 201


ensure_db()

if __name__ == "__main__":
    app.run(debug=True)
