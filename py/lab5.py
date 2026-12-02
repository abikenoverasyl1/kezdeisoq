# 5-зертхана: бета, гамма, логарифмдік-қалыпты, Вейбулл таралулары
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

N, K = 1000, 15
rng = np.random.default_rng(5)

# Гамма (α бүтін): α экспоненциал шаманың қосындысы = -(1/λ)·ln(r1·r2·…·rα)
def gamma_gen(alpha, lam, n):
    return -np.log(rng.random((n, alpha)).prod(axis=1)) / lam

# Бета: X = G1/(G1+G2), мұнда G1~Gamma(a), G2~Gamma(b)
def beta_gen(a, b, n):
    g1, g2 = gamma_gen(a, 1, n), gamma_gen(b, 1, n)
    return g1 / (g1 + g2)

# Логарифмдік-қалыпты: X = exp(m + σ·Z), Z~N(0;1) (ОШТ арқылы)
def lognorm_gen(mu, s, n):
    z = rng.random((n, 12)).sum(axis=1) - 6
    return np.exp(mu + s * z)

# Вейбулл (кері функция): X = b·(-ln r)^(1/a)
def weibull_gen(a, b, n):
    return b * (-np.log(rng.random(n))) ** (1 / a)

tests = [
    ("Бета(2; 3)",        beta_gen(2, 3, N),        stats.beta(2, 3)),
    ("Гамма(α=3, λ=1)",   gamma_gen(3, 1.0, N),     stats.gamma(3, scale=1.0)),
    ("Лог-қалыпты(0; 0.5)", lognorm_gen(0, 0.5, N), stats.lognorm(0.5, scale=np.exp(0))),
    ("Вейбулл(a=2, b=1)", weibull_gen(2, 1.0, N),   stats.weibull_min(2, scale=1.0)),
]

fig, axes = plt.subplots(2, 2, figsize=(11, 8))
for (name, x, dist), ax in zip(tests, axes.ravel()):
    counts, edges = np.histogram(x, bins=K)
    p = np.diff(dist.cdf(edges)); p = p / p.sum()
    chi2 = np.sum((counts - N*p)**2 / (N*p))
    lam = stats.kstest(x, dist.cdf).statistic * np.sqrt(N)
    print(f"{name:22s} M*={x.mean():.3f} (теория {dist.mean():.3f})  "
          f"D*={x.var(ddof=1):.3f} (теория {dist.var():.3f})  χ²={chi2:.1f}  λ={lam:.2f}")
    grid = np.linspace(edges[0], edges[-1], 300)
    ax.hist(x, bins=K, density=True, edgecolor="black")
    ax.plot(grid, dist.pdf(grid), "r"); ax.set_title(name)
print(f"χ²кр(0.95; {K-3}) = {stats.chi2.ppf(0.95, K-3):.2f},  λкр = 1.36")
plt.tight_layout(); plt.show()
