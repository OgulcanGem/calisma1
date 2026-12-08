import unittest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


class TahminTestleri(unittest.TestCase):
    def test_ana_sayfa(self):
        self.assertEqual(client.get("/").status_code, 200)
        self.assertEqual(client.get("/static/script.js").status_code, 200)
        self.assertEqual(client.get("/static/style.css").status_code, 200)
        self.assertEqual(client.get("/docs").status_code, 200)

    def test_ilk_tahmin(self):
        veri = client.post("/api/tahmin", json={"sayi": 73}).json()
        self.assertEqual(veri["tahmin"], 50)
        self.assertEqual(veri["sonuc"], "yanlis")
        self.assertEqual(veri["alt"], 51)

    def test_tum_sayilar(self):
        for sayi in range(101):
            with self.subTest(sayi=sayi):
                alt, ust = 0, 100
                for _ in range(7):
                    yanit = client.post("/api/tahmin", json={"sayi": sayi, "alt": alt, "ust": ust})
                    self.assertEqual(yanit.status_code, 200)
                    veri = yanit.json()
                    if veri["sonuc"] == "dogru":
                        self.assertEqual(veri["tahmin"], sayi)
                        break
                    alt, ust = veri["alt"], veri["ust"]
                else:
                    self.fail("Sayı 7 denemede bulunamadı.")

    def test_gecersiz_girdiler(self):
        for sayi in (-1, 101, 2.5, "50", True):
            self.assertEqual(client.post("/api/tahmin", json={"sayi": sayi}).status_code, 422)
        self.assertEqual(client.post("/api/tahmin", json={"sayi": 10, "alt": 20}).status_code, 400)
        self.assertEqual(client.post("/api/tahmin", json={"sayi": 50, "alt": 80, "ust": 20}).status_code, 400)


if __name__ == "__main__":
    unittest.main()
