# calisma1
ilk backend calismam
1. Projenin amacı
Bu projede frontend ile backend arasındaki iletişimi, REST API mantığını, GET ve POST isteklerini, JSON veri alışverişini, girdi doğrulamayı ve bir makine öğrenmesi modelinin backend'e entegrasyonunu öğrenmek amaçlanmıştır. Harici AI servisi, API anahtarı veya veri tabanı kullanılmaz.
2. Dosya yapısı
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
3. Kurulum ve çalıştırma (Windows / VS Code)
Python 3.11 veya 3.12 ve Git kurulu olmalıdır. ZIP dosyasını çıkart ve ai-sayi-tahmin klasörünü VS Code ile aç. Terminal > New Terminal menüsünden PowerShell aç.
python --version
python -m venv .venv
Sanal ortam, projenin kütüphanelerinin diğer Python projelerinden ayrı kalmasını sağlar. PowerShell aktivasyon izniyle uğraşmadan doğrudan sanal ortamdaki Python'u kullanabilirsin:
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
Alternatif olarak sanal ortamı etkinleştirdikten sonra daha kısa komutlar kullanılabilir:
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
PowerShell aktivasyonu engellerse ilk yöntemi kullan. Terminalde Uvicorn running on http://127.0.0.1:8000 mesajı göründüğünde aşağıdaki adresleri aç:
- Site: http://127.0.0.1:8000/
- Swagger API test ekranı: http://127.0.0.1:8000/docs
- OpenAPI JSON şeması: http://127.0.0.1:8000/openapi.json
main:app ifadesindeki main, main.py dosyasını, app ise bu dosyada tanımlanan FastAPI nesnesini ifade eder. --reload kod değiştiğinde geliştirme sunucusunun yeniden başlamasını sağlar. Sunucuyu kapatmak için terminalde Ctrl+C kullan.
