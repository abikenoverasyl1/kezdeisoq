# 7-зертхана: бір өлшемді кездейсоқ кезу (1-нұсқа: M = 20 қадам)
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

M = 20        # қадам саны
N = 2000      # жаяу жүргіншілер (тәжірибелер) саны
rng = np.random.default_rng(7)

# Әр қадам: +1 (оңға) немесе -1 (солға), ықтималдығы 0.5
steps = np.where(rng.random((N, M)) < 0.5, 1, -1)
x_final = steps.sum(axis=1)          # соңғы координата
dist = np.abs(x_final)               # бастан қашықтық

print(f"Орташа координата  <x>   = {x_final.mean():.3f}  (теория 0)")
print(f"Орташа квадрат     <x²>  = {np.mean(x_final**2):.2f}  (теория M = {M})")
# Дәл теория: биномдық таралу арқылы
k = np.arange(M + 1)
P_k = stats.binom.pmf(k, M, 0.5)          # k рет оңға жүру ықтималдығы
E_abs = np.sum(np.abs(2*k - M) * P_k)
print(f"Орташа қашықтық    <|x|> = {dist.mean():.3f}  (дәл теория {E_abs:.3f}, жуық √(2M/π) = {np.sqrt(2*M/np.pi):.3f})")
print(f"Түбір орташа квадрат     = {np.sqrt(np.mean(x_final**2)):.3f}  (теория √M = {np.sqrt(M):.3f})")

# Соңғы координата ≈ N(0; M) қалыпты заңына жуықтайды.
# x тек жұп мәндер алады, сондықтан гистограмма бағанының ені 2, тығыздықты 2-ге көбейтеміз.

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for i in range(15):
    ax[0].plot(np.concatenate([[0], np.cumsum(steps[i])]), lw=1)
ax[0].set_title("15 жүргіншінің жолы"); ax[0].set_xlabel("қадам"); ax[0].set_ylabel("x")
bins = np.arange(-M - 1, M + 2, 2)
ax[1].hist(x_final, bins=bins, density=True, edgecolor="black", label="модель")
g = np.linspace(-M, M, 300)
ax[1].plot(g, 2 * stats.norm.pdf(g, 0, np.sqrt(M)), "r", label="N(0; M)·2")
ax[1].set_title("Соңғы координатаның гистограммасы"); ax[1].legend()
plt.tight_layout(); plt.show()
