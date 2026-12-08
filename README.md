# AI Sayı Tahmini

HTML, CSS, JavaScript, Python, FastAPI ve Scikit-learn ile geliştirilmiş başlangıç seviyesinde bir web projesi.

Kullanıcı 0–100 arasında bir tam sayı girer. Makine öğrenmesi modeli, başlangıçta yalnızca 0–100 aralığını kullanarak bir tahmin üretir. Backend tahmini kullanıcının sayısıyla karşılaştırır ve doğru/yanlış bilgisini döndürür. Yanlış tahminlerde aralık daralır; kullanıcı tekrar tahmin düğmesine basarak oyunu sürdürür.

## 1. Projenin amacı

Bu projede frontend ile backend arasındaki iletişimi, REST API mantığını, GET ve POST isteklerini, JSON veri alışverişini, girdi doğrulamayı ve bir makine öğrenmesi modelinin backend'e entegrasyonunu öğrenmek amaçlanmıştır. Harici AI servisi, API anahtarı veya veri tabanı kullanılmaz.

## 2. Dosya yapısı

```text
ai-sayi-tahmin/
├── main.py               # Backend ve API endpoint'leri
├── ai_model.py           # Model eğitimi ve tahmin fonksiyonu
├── static/
│   ├── index.html        # Frontend HTML
│   ├── style.css         # Frontend tasarımı
│   └── script.js         # API istekleri ve oyun durumu
├── requirements.txt      # Projenin bağımlılıkları
├── requirements-dev.txt  # Test bağımlılıkları
├── test_api.py            # Otomatik API testleri
├── .gitignore            # Git'e eklenmeyecek dosyalar
└── README.md             # Proje açıklaması
```

## 3. Kurulum ve çalıştırma (Windows / VS Code)

Python 3.11 veya 3.12 ve Git kurulu olmalıdır. ZIP dosyasını çıkart ve `ai-sayi-tahmin` klasörünü VS Code ile aç. Terminal > New Terminal menüsünden PowerShell aç.

```powershell
python --version
python -m venv .venv
```

Sanal ortam, projenin kütüphanelerinin diğer Python projelerinden ayrı kalmasını sağlar. PowerShell aktivasyon izniyle uğraşmadan doğrudan sanal ortamdaki Python'u kullanabilirsin:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Alternatif olarak sanal ortamı etkinleştirdikten sonra daha kısa komutlar kullanılabilir:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

PowerShell aktivasyonu engellerse ilk yöntemi kullan. Terminalde `Uvicorn running on http://127.0.0.1:8000` mesajı göründüğünde aşağıdaki adresleri aç:

- Site: http://127.0.0.1:8000/
- Swagger API test ekranı: http://127.0.0.1:8000/docs
- OpenAPI JSON şeması: http://127.0.0.1:8000/openapi.json

`main:app` ifadesindeki `main`, `main.py` dosyasını, `app` ise bu dosyada tanımlanan FastAPI nesnesini ifade eder. `--reload` kod değiştiğinde geliştirme sunucusunun yeniden başlamasını sağlar. Sunucuyu kapatmak için terminalde Ctrl+C kullan.

## 4. Backend nedir ve bu projede ne yapar?

Backend, uygulamanın sunucu tarafıdır. Frontend kullanıcı arayüzünü gösterir; backend ise istekleri karşılar, girdileri doğrular, makine öğrenmesi modelini çalıştırır ve sonuç üretir.

```mermaid
flowchart TD
    A[Kullanıcı / HTML] --> B[JavaScript fetch]
    B -->|POST JSON| C[FastAPI / main.py]
    C --> D[Girdi doğrulama]
    D -->|Alt ve üst sınır| E[Scikit-learn / ai_model.py]
    E -->|Tahmin| F[Backend karşılaştırması]
    F -->|JSON cevap| B
    B --> G[Ekrana sonucu yaz]
```

Bu projede backend ve frontend aynı sunucu üzerinden çalışır. Bu yüzden ayrı frontend sunucusuna veya CORS ayarına gerek yoktur. Tarayıcıdaki HTML dosyasını doğrudan çift tıklayarak açmak yerine FastAPI adresi kullanılmalıdır.

### 4.1. FastAPI uygulamasını oluşturma

`main.py` içerisinde:

```python
from fastapi import FastAPI

app = FastAPI(title="AI Sayı Tahmin API", version="1.0")
```

`FastAPI()` uygulamayı oluşturur. `app` nesnesi üzerinden hangi URL'nin hangi Python fonksiyonunu çalıştıracağı belirlenir.

### 4.2. GET ve POST endpoint'leri

Endpoint, API'de bir işlemin erişildiği adrestir.

| HTTP metodu | Endpoint | Açıklama |
| --- | --- | --- |
| GET | `/` | HTML sayfasını döndürür |
| GET | `/static/style.css` | CSS dosyasını döndürür |
| GET | `/static/script.js` | JavaScript dosyasını döndürür |
| POST | `/api/tahmin` | Tahmin üretir ve sonucu JSON döndürür |
| GET | `/docs` | FastAPI'nin oluşturduğu Swagger arayüzü |

GET genellikle veri almak, POST ise sunucuya veri gönderip bir işlem yaptırmak için kullanılır. Bu projede tahmin isteği bir JSON gövdesi içerdiğinden POST seçilmiştir.

```python
@app.post("/api/tahmin")
def tahmin_yap(istek: TahminIstegi):
    # İstek geldiğinde bu fonksiyon çalışır.
    ...
```

`@app.post(...)` bir decorator'dır. FastAPI'ye belirtilen adrese POST isteği geldiğinde hangi fonksiyonun çağrılacağını bildirir.

### 4.3. API'ye gelen veriyi doğrulama (Pydantic)

```python
from pydantic import BaseModel, Field

class TahminIstegi(BaseModel):
    sayi: int = Field(ge=0, le=100, strict=True)
    alt: int = Field(default=0, ge=0, le=100, strict=True)
    ust: int = Field(default=100, ge=0, le=100, strict=True)
```

Bu sınıf, frontend'in göndereceği JSON'un biçimini tanımlar.

- `sayi`: Kullanıcının tuttuğu sayı (zorunlu).
- `alt`: Modelin araştıracağı aralığın alt sınırı (varsayılan 0).
- `ust`: Üst sınır (varsayılan 100).
- `ge=0`, `le=100`: Sayının 0'dan küçük veya 100'den büyük olmasını engeller.
- `strict=True`: Ondalıklı sayı, metin veya boolean yerine gerçek tam sayı ister.

Örneğin 101 gönderilirse FastAPI, fonksiyonun tahmin kısmını çalıştırmadan HTTP 422 hatası döndürür. Alanların tek tek geçerli olması yeterli değildir; backend ayrıca `alt <= sayi <= ust` kontrolü yapar. Aralık tutarsızsa HTTP 400 döndürür.

### 4.4. AI modelini backend'e bağlama

```python
from ai_model import sayi_tahmin_et

# tahmin_yap fonksiyonunun içerisinde:
tahmin = sayi_tahmin_et(alt, ust)
```

`import` sayesinde farklı bir dosyada yazılan fonksiyon backend'de kullanılabilir. AI modeline kullanıcının tuttuğu gerçek sayı gönderilmez; yalnızca alt ve üst sınırlar gönderilir. Böylece model gerçek cevabı doğrudan kopyalayamaz. Backend ise doğru/yanlış kontrolü yapmak için kullanıcının sayısını bilir.

### 4.5. Sonucu kontrol etme

```python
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
```

İlk tahmin 50, gerçek sayı 73 ise 50 ve altındaki sayılar elenir. Yeni aralık 51–100 olur. Tersi durumda üst sınır küçültülür.

### 4.6. JSON cevabı döndürme

```python
return {
    "tahmin": tahmin,
    "sonuc": sonuc,
    "mesaj": mesaj,
    "alt": alt,
    "ust": ust,
}
```

Bu Python sözlüğü FastAPI tarafından otomatik olarak JSON cevabına dönüştürülür. Başarılı bir HTTP isteği, AI tahmini yanlış olsa da HTTP 200 döndürür; çünkü istek teknik olarak başarılıdır. Tahminin sonucu ayrı bir `sonuc` alanından okunur.

## 5. Yapay zekâ nasıl çalışıyor?

`ai_model.py` dosyasında Scikit-learn kütüphanesinin `LinearRegression` algoritması kullanılmıştır. Hazır olan şey algoritmadır; modelin eğitim verilerini bu proje oluşturur.

```python
X = []
y = []

for alt in range(101):
    for ust in range(alt, 101):
        X.append([alt, ust])
        y.append((alt + ust) / 2)
```

Burada 0–100 arasındaki tüm geçerli alt/üst sınır kombinasyonları kullanılır. Toplam 5.151 eğitim örneği vardır.

| Girdi (X) | Hedef (y) |
| --- | ---: |
| [0, 100] | 50 |
| [0, 20] | 10 |
| [20, 40] | 30 |
| [51, 100] | 75.5 |

`X`, modelin kullanacağı iki özelliktir. `y`, modelin öğrenmesini istediğimiz hedef değerdir.

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X, y)
```

`fit` modeli eğitim verilerine uydurur. Lineer regresyon, yaklaşık olarak `tahmin = 0.5 * alt + 0.5 * ust` ilişkisini öğrenir. Eğitim, backend açılırken bir kez gerçekleşir (her istek sırasında tekrar eğitilmez).

```python
def sayi_tahmin_et(alt, ust):
    tahmin = int(round(float(model.predict([[alt, ust]])[0])))
    return max(alt, min(ust, tahmin))
```

`predict` eğitilmiş modelden tahmin alır. `[0]` ilk tahmin değerini seçer. `round` ve `int` tahmini tam sayıya çevirir. Son satır tahminin aralığın dışına çıkmamasını sağlar.

**Önemli:** Bu bir eğitim amaçlı makine öğrenmesi entegrasyonudur. Model rastgele bir gizli sayıyı önceden bilemez; her seferinde aralığın yaklaşık ortasını önerir. Backend'in yaptığı karşılaştırma ve aralığı daraltma işlemi ikili arama (binary search) mantığıdır. Normalde bu problem için doğrudan `(alt + ust) // 2` kullanmak daha basit ve daha verimlidir. Burada Scikit-learn özellikle model eğitimi ve API entegrasyonunu göstermek için kullanılmıştır. Oyun sırasında model yeniden eğitilmez, kullanıcının önceki oyunlarından öğrenmez ve ayrı bir test veri seti üzerinden genelleme başarısı iddia edilmez.

## 6. Frontend ile backend nasıl iletişim kuruyor?

`static/script.js` içerisinde:

```javascript
const response = await fetch("/api/tahmin", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ sayi: sayi, alt: alt, ust: ust })
});

if (!response.ok) throw new Error("API isteği başarısız oldu.");
const veri = await response.json();
```

`fetch`, tarayıcıdan sunucuya HTTP isteği yapar. `method` isteğin POST olduğunu belirtir. `Content-Type`, gövdenin JSON olduğunu sunucuya bildirir. `JSON.stringify`, JavaScript nesnesini JSON metnine çevirir. `await`, asenkron işlemin cevabının gelmesini bekler; `response.json()` JSON cevabını JavaScript nesnesine dönüştürür.

```javascript
alt = veri.alt;
ust = veri.ust;
deneme++;
document.getElementById("tahmin").textContent = veri.tahmin;
```

Frontend yeni aralığı ve deneme sayısını saklar, sonucu ekrana yazar. Sonraki düğme tıklamasında yeni aralık API'ye gönderilir. Backend her isteği bağımsız işler; oyun oturumu veritabanında saklanmaz. Bu basit tasarımda sayfa yenilenince oyun sıfırlanır. Kullanıcı sayısını backend'e göndermek yalnızca otomatik doğruluk kontrolü içindir; güvenli, hileye dayanıklı bir çok oyunculu oyun tasarımı değildir.

## 7. API'yi frontend olmadan test etme

Sunucu çalışırken `http://127.0.0.1:8000/docs` adresini aç. `POST /api/tahmin` bölümünde **Try it out** düğmesine bas. Aşağıdaki JSON'u yaz ve **Execute** düğmesine bas.

İstek:

```json
{
  "sayi": 73,
  "alt": 0,
  "ust": 100
}
```

Beklenen cevap (HTTP 200):

```json
{
  "tahmin": 50,
  "sonuc": "yanlis",
  "mesaj": "Yanlış! Tutulan sayı daha büyük.",
  "alt": 51,
  "ust": 100
}
```

Sonraki istek için `alt` alanını 51 yap. Doğru tahmini doğrudan denemek için `sayi: 50`, `alt: 0`, `ust: 100` gönder.

PowerShell üzerinden de API test edilebilir. Sunucuyu bir terminalde açık tut, ikinci terminalde şu komutu çalıştır:

```powershell
Invoke-RestMethod -Uri 'http://127.0.0.1:8000/api/tahmin' -Method Post -ContentType 'application/json' -Body '{"sayi":73,"alt":0,"ust":100}'
```

## 8. Otomatik testler

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m unittest -v
```

TestClient, harici bir sunucu başlatmadan API'ye test isteği göndermeyi sağlar. `test_api.py` ana sayfa ve statik dosyaları, Swagger sayfasını, ilk tahmini, geçersiz girişleri ve 0–100 arasındaki 101 olası sayının tamamını kontrol eder. Bütün sayılar en fazla 7 tahminde bulunmalıdır. Bu testler modelin genel amaçlı zekâsını değil, bu oyunun API ve aralık daraltma mantığını doğrular.



## 9. Öğrenilen temel kavramlar

- HTTP GET ve POST işlemleri, API ve endpoint oluşturma
- Pydantic ile girdi doğrulama, HTTP durum kodları
- Python modülleri arasında fonksiyon kullanımı
- Scikit-learn ile eğitim verisi oluşturma, `fit` ve `predict` kullanımı
- Frontend'den `fetch` ile JSON gönderme ve cevap alma
- Swagger ve otomatik testlerle backend'i doğrulama
- Git ile sürüm kontrolü ve GitHub'a proje yükleme

Projenin sonraki sürümlerinde SQLite ile oyun geçmişi, kullanıcı hesapları veya ayrı bir frontend sunucusu eklenebilir. İlk sürümde anlaşılır bir API entegrasyonuna odaklanılmıştır.
