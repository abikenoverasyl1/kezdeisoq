# Лабораторная 7: одномерное случайное блуждание (вариант 1: M = 20 шагов)
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

M = 20        # число шагов
N = 2000      # число пешеходов (опытов)
rng = np.random.default_rng(7)

# Каждый шаг: +1 (вправо) или -1 (влево) с вероятностью 0.5
steps = np.where(rng.random((N, M)) < 0.5, 1, -1)
x_final = steps.sum(axis=1)          # конечная координата
dist = np.abs(x_final)               # расстояние от начала

print(f"Средняя координата <x>   = {x_final.mean():.3f}  (теория 0)")
print(f"Средний квадрат    <x²>  = {np.mean(x_final**2):.2f}  (теория M = {M})")
# Точная теория: через биномиальное распределение
k = np.arange(M + 1)
P_k = stats.binom.pmf(k, M, 0.5)          # вероятность k шагов вправо
E_abs = np.sum(np.abs(2*k - M) * P_k)
print(f"Среднее расстояние <|x|> = {dist.mean():.3f}  (точно {E_abs:.3f}, приближённо √(2M/π) = {np.sqrt(2*M/np.pi):.3f})")
print(f"Корень ср. квадрата      = {np.sqrt(np.mean(x_final**2)):.3f}  (теория √M = {np.sqrt(M):.3f})")

# Конечная координата ≈ N(0; M) — нормальный закон.
# x принимает только чётные значения: ширина столбца 2, плотность умножаем на 2.

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for i in range(15):
    ax[0].plot(np.concatenate([[0], np.cumsum(steps[i])]), lw=1)
ax[0].set_title("Пути 15 пешеходов"); ax[0].set_xlabel("шаг"); ax[0].set_ylabel("x")
bins = np.arange(-M - 1, M + 2, 2)
ax[1].hist(x_final, bins=bins, density=True, edgecolor="black", label="модель")
g = np.linspace(-M, M, 300)
ax[1].plot(g, 2 * stats.norm.pdf(g, 0, np.sqrt(M)), "r", label="N(0; M)·2")
ax[1].set_title("Гистограмма конечной координаты"); ax[1].legend()
plt.tight_layout(); plt.show()
