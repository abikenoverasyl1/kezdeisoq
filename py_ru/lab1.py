# Лабораторная 1: мультипликативный генератор Лемера (вариант 1)
import numpy as np
import matplotlib.pyplot as plt

# ---- данные варианта 1 (поменяй под свой вариант) ----
Y0 = 4003      # начальное число (должно быть нечётным)
M  = 4096      # модуль m = 2^12
A  = 5         # множитель (a mod 8 = 5)
N  = 256       # объём выборки
K  = 16        # число интервалов

# Шаг 1: y(n+1) = a*y(n) mod m,  x = y/m
def lehmer(y0, a, m, n):
    y, xs = y0, []
    for _ in range(n):
        y = (a * y) % m
        xs.append(y / m)
    return np.array(xs)

x = lehmer(Y0, A, M, N)
print("Первые 10 чисел:", np.round(x[:10], 4))

# Шаг 2: статистические оценки
m1 = x.mean()                 # мат. ожидание (теория 1/2)
D  = x.var(ddof=1)            # дисперсия     (теория 1/12)
m2 = np.mean(x**2)            # 2-й момент    (теория 1/3)
m3 = np.mean(x**3)            # 3-й момент    (теория 1/4)
print(f"M = {m1:.4f}  (теория 0.5000)")
print(f"D = {D:.4f}  (теория {1/12:.4f})")
print(f"m2 = {m2:.4f} (теория {1/3:.4f})")
print(f"m3 = {m3:.4f} (теория 0.2500)")

# Шаг 3: таблица частот
counts, edges = np.histogram(x, bins=K, range=(0, 1))
freq = counts / N
for i in range(K):
    print(f"[{edges[i]:.4f}; {edges[i+1]:.4f})  n = {counts[i]:3d}  p* = {freq[i]:.4f}")

# Шаг 4: гистограмма и статистическая функция распределения
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].bar(edges[:-1], freq, width=1/K, align="edge", edgecolor="black")
ax[0].axhline(1/K, color="red", ls="--", label="теория 1/K")
ax[0].set_title("Гистограмма частот"); ax[0].legend()
xs = np.sort(x)
ax[1].step(xs, np.arange(1, N + 1) / N, where="post", label="F*(x)")
ax[1].plot([0, 1], [0, 1], "r--", label="F(x) = x")
ax[1].set_title("Статистическая функция распределения"); ax[1].legend()
plt.tight_layout(); plt.show()
