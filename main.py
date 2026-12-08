from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from ai_model import sayi_tahmin_et

app = FastAPI(title="AI Sayı Tahmin API", version="1.0")
KLASOR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=KLASOR / "static"), name="static")


# API'nin alacağı JSON verisinin şeması.
class TahminIstegi(BaseModel):
    sayi: int = Field(ge=0, le=100, strict=True)
    alt: int = Field(default=0, ge=0, le=100, strict=True)
    ust: int = Field(default=100, ge=0, le=100, strict=True)


@app.get("/", include_in_schema=False)
def ana_sayfa():
    return FileResponse(KLASOR / "static" / "index.html")


@app.post("/api/tahmin")
def tahmin_yap(istek: TahminIstegi):
    alt = istek.alt
    ust = istek.ust
    sayi = istek.sayi

    if not alt <= sayi <= ust:
        raise HTTPException(status_code=400, detail="Sayı geçerli aralıkta olmalı.")

    # AI sadece alt ve üst sınır ile tahmin yapar.
    tahmin = sayi_tahmin_et(alt, ust)

    # Backend, AI tahminini gerçek sayı ile karşılaştırır.
    if tahmin == sayi:
        sonuc = "dogru"
        mesaj = "Doğru! Yapay zekâ sayıyı buldu."
    elif tahmin < sayi:
        sonuc = "yanlis"
        mesaj = "Yanlış! Tutulan sayı daha büyük."
        alt = tahmin + 1
    else:
        sonuc = "yanlis"
        mesaj = "Yanlış! Tutulan sayı daha küçük."
        ust = tahmin - 1

    # Python sözlüğü FastAPI tarafından JSON'a çevrilir.
    return {
        "tahmin": tahmin,
        "sonuc": sonuc,
        "mesaj": mesaj,
        "alt": alt,
        "ust": ust,
    }
