# 9-зертхана: тәжірибені тактикалық жоспарлау (7-зертхана моделі, M = 20)
import numpy as np
from scipy import stats

M = 20
rng = np.random.default_rng(9)
def experiment(n):
    """n рет кездейсоқ кезу жасап, қашықтықтарды қайтарады"""
    steps = np.where(rng.random((n, M)) < 0.5, 1, -1)
    return np.abs(steps.sum(axis=1)).astype(float)

k = np.arange(M + 1)
E_abs = np.sum(np.abs(2*k - M) * stats.binom.pmf(k, M, 0.5))   # дәл теория
beta = 0.95
t = stats.norm.ppf((1 + beta) / 2)        # t = 1.96

# ---- 1-бөлім: орташа мәнді ε дәлдікпен бағалау ----
pilot = experiment(100)                   # сынамалық тәжірибе
s = pilot.std(ddof=1)
eps = 0.1                                 # қажетті дәлдік
N_mean = int(np.ceil((t * s / eps) ** 2))
print(f"Сынама: <|x|> = {pilot.mean():.3f}, σ* = {s:.3f}")
print(f"Орташа үшін тәжірибе саны: N = (t·σ/ε)² = {N_mean}")
main = experiment(N_mean)
half = t * main.std(ddof=1) / np.sqrt(N_mean)
print(f"Нәтиже: <|x|> = {main.mean():.3f} ± {half:.3f}  (теория {E_abs:.3f})")

# ---- 2-бөлім: дисперсияны ε2 дәлдікпен бағалау ----
D_pilot = pilot.var(ddof=1)
eps2 = 0.5
N_var = int(np.ceil(1 + 2 * (t * D_pilot / eps2) ** 2))
print(f"\nСынама: D* = {D_pilot:.3f}")
print(f"Дисперсия үшін тәжірибе саны: N = 1 + 2(t·D/ε)² = {N_var}")
main2 = experiment(N_var)
print(f"Нәтиже: D* = {main2.var(ddof=1):.3f}  (теория M - <|x|>² = {M - E_abs**2:.3f})")

# Таралуды қалыпты заңмен жуықтау мақсаттылығы
print(f"\nАсимметрия = {stats.skew(main):.3f}, эксцесс = {stats.kurtosis(main):.3f}")
