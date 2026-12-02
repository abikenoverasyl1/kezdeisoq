# 2-зертхана: генератор сапасын тексеру (1-нұсқа: жанама белгі)
import numpy as np
from scipy import stats

# 1-зертханадағы генераторды қайта қолданамыз
Y0, M, A, N, K = 4003, 4096, 5, 256, 16
def lehmer(y0, a, m, n):
    y, xs = y0, []
    for _ in range(n):
        y = (a * y) % m
        xs.append(y / m)
    return np.array(xs)
x = lehmer(Y0, A, M, N)

# ---- 1) Пирсонның хи-квадрат критериі ----
counts, _ = np.histogram(x, bins=K, range=(0, 1))
expected = N / K
chi2 = np.sum((counts - expected) ** 2 / expected)
chi2_kr = stats.chi2.ppf(0.95, df=K - 1)
print(f"χ² = {chi2:.3f},  χ²кр(0.95; {K-1}) = {chi2_kr:.3f}")
print("Пирсон:", "қабылданады ✓" if chi2 < chi2_kr else "қабылданбайды ✗")

# ---- 2) Колмогоров критериі ----
xs = np.sort(x)
F_emp_hi = np.arange(1, N + 1) / N
F_emp_lo = np.arange(0, N) / N
Dn = max(np.max(F_emp_hi - xs), np.max(xs - F_emp_lo))
lam = Dn * np.sqrt(N)
print(f"D = {Dn:.4f},  λ = D·√N = {lam:.3f},  λкр = 1.36")
print("Колмогоров:", "қабылданады ✓" if lam < 1.36 else "қабылданбайды ✗")

# ---- 3) Жанама белгі бойынша тексеру (1-нұсқа) ----
# Сандарды жұпқа бөлеміз: (x1,x2), (x3,x4), ...
pairs = x[: N // 2 * 2].reshape(-1, 2)
Nc = int(np.sum(pairs[:, 0] ** 2 + pairs[:, 1] ** 2 < 1))   # шеңбер ішіне түскендер
p_hat = 2 * Nc / N
t = 1.96                                                     # β = 0.95
delta = t * np.sqrt(np.pi * (4 - np.pi) / (8 * N))
low, high = np.pi / 4 - delta, np.pi / 4 + delta
print(f"Nc = {Nc},  2Nc/N = {p_hat:.4f},  π/4 = {np.pi/4:.4f}")
print(f"Шекаралар: [{low:.4f}; {high:.4f}]")
print("Жанама белгі:", "қабылданады ✓" if low <= p_hat <= high else "қабылданбайды ✗")
print(f"π бағасы: 4·Nc/(N/2) = {4 * Nc / (N / 2):.4f}")
