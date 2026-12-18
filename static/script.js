// İçerikler sayfası: kartları API'den bir kez çek, filtrelemeyi tarayıcıda yap
const kartlarKutu = document.getElementById("kartlar");
const aramaInput = document.getElementById("arama");
const temizleBtn = document.getElementById("temizle");
const sayacEl = document.getElementById("sayac");
const bosMesaj = document.getElementById("bos-mesaj");

let tumKartlar = [];

function normalize(metin) {
  return metin.trim().toLocaleLowerCase("tr");
}

function kartOlustur(k) {
  const kart = document.createElement("article");
  kart.className = "kart";
  const h = document.createElement("h2");
  h.textContent = k.baslik;
  const p = document.createElement("p");
  p.textContent = k.aciklama;
  kart.append(h, p);
  if (k.bilgi) {
    const b = document.createElement("p");
    b.className = "bilgi";
    b.textContent = k.bilgi;
    kart.append(b);
  }
  return kart;
}

function filtrele() {
  const sorgu = normalize(aramaInput.value);
  let eslesen = 0;
  tumKartlar.forEach(({ veri, el }) => {
    const gorunur = sorgu === "" || normalize(veri.baslik).includes(sorgu);
    el.hidden = !gorunur;
    if (gorunur) eslesen++;
  });
  sayacEl.textContent = eslesen + " sonuç";
  bosMesaj.hidden = eslesen !== 0;
}

async function kartlariYukle() {
  try {
    const yanit = await fetch("/api/icerikler");
    const veri = await yanit.json();
    veri.forEach((k) => {
      const el = kartOlustur(k);
      kartlarKutu.append(el);
      tumKartlar.push({ veri: k, el });
    });
    filtrele();
  } catch (e) {
    sayacEl.textContent = "İçerikler yüklenemedi.";
  }
}

if (kartlarKutu) {
  aramaInput.addEventListener("input", filtrele);
  temizleBtn.addEventListener("click", () => {
    aramaInput.value = "";
    filtrele();
    aramaInput.focus();
  });
  kartlariYukle();
}

// Ekle sayfası
const form = document.getElementById("ekle-form");
if (form) {
  const mesaj = document.getElementById("mesaj");
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const baslik = form.baslik.value.trim();
    const aciklama = form.aciklama.value.trim();
    const bilgi = form.bilgi.value.trim();
    mesaj.className = "";
    if (!baslik) {
      mesaj.textContent = "Hata: Başlık boş olamaz.";
      mesaj.className = "hata";
      form.baslik.focus();
      return;
    }
    if (!aciklama) {
      mesaj.textContent = "Hata: Açıklama boş olamaz.";
      mesaj.className = "hata";
      form.aciklama.focus();
      return;
    }
    try {
      const yanit = await fetch("/api/icerikler", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ baslik, aciklama, bilgi }),
      });
      const sonuc = await yanit.json();
      if (!yanit.ok) {
        mesaj.textContent = "Hata: " + (sonuc.hata || "Kayıt oluşturulamadı.");
        mesaj.className = "hata";
        return;
      }
      mesaj.textContent = "“" + sonuc.baslik + "” kaydedildi. İçerikler sayfasında görebilirsiniz.";
      mesaj.className = "basari";
      form.reset();
    } catch (err) {
      mesaj.textContent = "Hata: Sunucuya ulaşılamadı.";
      mesaj.className = "hata";
    }
  });
}
