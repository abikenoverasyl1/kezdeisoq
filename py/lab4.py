# 4-зертхана: қалыпты таралу N(3; 1) (1-нұсқа: жуықтау әдісі + ОШТ)
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

m, sigma2 = 3.0, 1.0          # N(m; σ²)
sigma = np.sqrt(sigma2)
N, K = 1000, 15
rng = np.random.default_rng(4)

# 1-әдіс. Орталық шекті теорема: 12 кездейсоқ санды қосып, 6-ны аламыз
def clt_normal(n):
    r = rng.random((n, 12))
    z = r.sum(axis=1) - 6          # ≈ N(0;1)
    return m + sigma * z

# 2-әдіс. Жуықтау әдісі (дөрекі әдіс: құйрықтары қалыпты заңнан қалыңдау,
#          сондықтан χ² гипотезаны қабылдамауы мүмкін — мұны қорытындыда жаз):
# x = (1/k)·ln((1+r)/(1-r)),  k = √(8/π)
def approx_normal(n):
    k = np.sqrt(8 / np.pi)
    r = rng.random(n)
    z = np.log((1 + r) / (1 - r)) / k
    sign = np.where(rng.random(n) < 0.5, -1, 1)   # ± тең ықтималдықпен
    return m + sigma * sign * z

for name, gen in [("ОШТ", clt_normal), ("Жуықтау", approx_normal)]:
    x = gen(N)
    counts, edges = np.histogram(x, bins=K)
    p = np.diff(stats.norm.cdf(edges, m, sigma))
    p = p / p.sum()
    chi2 = np.sum((counts - N*p)**2 / (N*p))
    ks = stats.kstest(x, stats.norm(m, sigma).cdf).statistic * np.sqrt(N)
    print(f"--- {name} ---")
    print(f"M* = {x.mean():.4f} (теория {m}),  D* = {x.var(ddof=1):.4f} (теория {sigma2})")
    print(f"χ² = {chi2:.2f} (χ²кр = {stats.chi2.ppf(0.95, K-3):.2f}),  λ = {ks:.3f} (λкр = 1.36)")

    grid = np.linspace(m - 4*sigma, m + 4*sigma, 400)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].hist(x, bins=K, density=True, edgecolor="black")
    ax[0].plot(grid, stats.norm.pdf(grid, m, sigma), "r"); ax[0].set_title(name + ": гистограмма")
    ax[1].step(np.sort(x), np.arange(1, N+1)/N, where="post")
    ax[1].plot(grid, stats.norm.cdf(grid, m, sigma), "r--"); ax[1].set_title("F*(x) және F(x)")
    plt.tight_layout(); plt.show()
