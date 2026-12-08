let alt = 0;
let ust = 100;
let deneme = 0;
let oyunBitti = false;

const form = document.getElementById("oyun-formu");
const sayiInput = document.getElementById("sayi");
const tahminBtn = document.getElementById("tahmin-btn");
const sifirlaBtn = document.getElementById("sifirla-btn");
const mesaj = document.getElementById("mesaj");

form.addEventListener("submit", async (event) => {
    event.preventDefault(); // Sayfa yeniden yüklenmesin.
    if (oyunBitti) return;

    const sayi = Number(sayiInput.value);
    if (sayiInput.value === "" || !Number.isInteger(sayi) || sayi < 0 || sayi > 100) {
        mesaj.textContent = "0–100 arasında bir tam sayı gir.";
        mesaj.className = "hata";
        return;
    }

    tahminBtn.disabled = true;
    sifirlaBtn.disabled = true;
    sayiInput.disabled = true;

    try {
        // Frontend, backend'e JSON verisi gönderir.
        const response = await fetch("/api/tahmin", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ sayi: sayi, alt: alt, ust: ust })
        });

        if (!response.ok) throw new Error("API isteği başarısız oldu.");
        const veri = await response.json();

        // Backend'den dönen JSON ile ekranı güncelle.
        alt = veri.alt;
        ust = veri.ust;
        deneme++;
        document.getElementById("tahmin").textContent = veri.tahmin;
        document.getElementById("deneme").textContent = deneme;
        document.getElementById("aralik").textContent = `${alt} – ${ust}`;
        mesaj.textContent = veri.mesaj;
        mesaj.className = veri.sonuc;

        const kayit = document.createElement("li");
        kayit.textContent = `${veri.tahmin} — ${veri.mesaj}`;
        document.getElementById("gecmis").appendChild(kayit);

        oyunBitti = veri.sonuc === "dogru";
        tahminBtn.textContent = oyunBitti ? "Sayı bulundu!" : "Tekrar tahmin et";
    } catch (error) {
        mesaj.textContent = "Backend ile iletişim kurulamadı. Tekrar dene.";
        mesaj.className = "hata";
        console.error(error);
        if (deneme === 0) sayiInput.disabled = false;
    } finally {
        tahminBtn.disabled = oyunBitti;
        sifirlaBtn.disabled = false;
    }
});

sifirlaBtn.addEventListener("click", () => {
    alt = 0;
    ust = 100;
    deneme = 0;
    oyunBitti = false;
    form.reset();
    sayiInput.disabled = false;
    tahminBtn.disabled = false;
    tahminBtn.textContent = "AI tahmin etsin";
    document.getElementById("tahmin").textContent = "—";
    document.getElementById("deneme").textContent = "0";
    document.getElementById("aralik").textContent = "0 – 100";
    document.getElementById("gecmis").replaceChildren();
    mesaj.textContent = "Henüz tahmin yapılmadı.";
    mesaj.className = "";
    sayiInput.focus();
});
