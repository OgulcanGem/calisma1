from sklearn.linear_model import LinearRegression

# Modelin eğitim verileri: [alt sınır, üst sınır] -> ortalama.
X = []
y = []

for alt in range(101):
    for ust in range(alt, 101):
        X.append([alt, ust])
        y.append((alt + ust) / 2)

# Model sunucu açıldığında bir kez eğitilir.
model = LinearRegression()
model.fit(X, y)


def sayi_tahmin_et(alt: int, ust: int) -> int:
    # Model kullanıcının tuttuğu sayıyı görmez; sadece aralığı bilir.
    tahmin = int(round(float(model.predict([[alt, ust]])[0])))
    return max(alt, min(ust, tahmin))
