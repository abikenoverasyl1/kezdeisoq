# 3-зертхана: берілген таралу заңы бар кездейсоқ шама (1-нұсқа: іріктеу әдісі)
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# 1-нұсқа: F(x) = 0.4(x-1)^3+0.4,  x∈[0;0.5)
#                0.3x+0.2,         x∈[0.5;1.5)
#                0.4(x-1)^3+0.6,  x∈[1.5;2]
def F(x):
    x = np.asarray(x, dtype=float)
    return np.where(x < 0.5, 0.4*(x-1)**3 + 0.4,
           np.where(x < 1.5, 0.3*x + 0.2, 0.4*(x-1)**3 + 0.6))

# Тығыздық f(x) = F'(x)
def f(x):
    x = np.asarray(x, dtype=float)
    return np.where((x < 0.5) | (x >= 1.5), 1.2*(x-1)**2, 0.3)

a, b = 0.0, 2.0      # шама аралығы
fmax = 1.2           # тығыздықтың ең үлкен мәні
N, K = 1000, 15
rng = np.random.default_rng(1)

# Іріктеу (Нейман) әдісі: нүкте лақтырамыз, f(x) астына түссе — аламыз
sample, tries = [], 0
while len(sample) < N:
    r1, r2 = rng.random(), rng.random()
    xx = a + (b - a) * r1
    yy = fmax * r2
    tries += 1
    if yy <= f(xx):
        sample.append(xx)
x = np.array(sample)
print(f"Тәжірибе саны: {tries}, қабылданғаны: {N} (тиімділік {N/tries:.2f})")

# Бағалар
M_teor = 1.0                          # f(x) x=1 нүктесіне симметриялы
grid = np.linspace(a, b, 20001)
D_teor = np.trapezoid((grid - 1)**2 * f(grid), grid)
print(f"M* = {x.mean():.4f}  (теория {M_teor:.4f})")
print(f"D* = {x.var(ddof=1):.4f}  (теория {D_teor:.4f})")

# Пирсон критериі
counts, edges = np.histogram(x, bins=K, range=(a, b))
p = np.diff(F(edges)); p[-1] += 1 - p.sum()
chi2 = np.sum((counts - N*p)**2 / (N*p))
print(f"χ² = {chi2:.2f},  χ²кр = {stats.chi2.ppf(0.95, K-1):.2f}")

# Колмогоров критериі
xs = np.sort(x)
Dn = np.max(np.abs(np.arange(1, N+1)/N - F(xs)))
print(f"λ = {Dn*np.sqrt(N):.3f}  (λкр = 1.36)")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].hist(x, bins=K, range=(a, b), density=True, edgecolor="black", label="гистограмма")
ax[0].plot(grid, f(grid), "r", label="f(x)"); ax[0].legend()
ax[1].step(xs, np.arange(1, N+1)/N, where="post", label="F*(x)")
ax[1].plot(grid, F(grid), "r--", label="F(x)"); ax[1].legend()
plt.tight_layout(); plt.show()
