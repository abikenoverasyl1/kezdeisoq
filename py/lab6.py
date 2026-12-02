# 6-зертхана: Монте-Карло әдісі (1-нұсқа: екі ракеталы жойғыш)
import numpy as np

# ---- ықтималдықтар (оқытушы берген мәндерді қой) ----
p1 = 0.8    # жойғыш шабуыл позициясына шығады
p2 = 0.6    # ракета нысана маңына жетеді
p3 = 0.7    # маңына жеткен ракета нысананы жояды
N  = 10000  # тәжірибе саны
rng = np.random.default_rng(2026)

hits = 0
for _ in range(N):
    if rng.random() < p1:                    # позицияға шықты ма?
        destroyed = False
        for _rocket in range(2):             # екі ракета, бір-біріне тәуелсіз
            if rng.random() < p2 and rng.random() < p3:
                destroyed = True
        if destroyed:
            hits += 1

P_mc = hits / N
t = 1.96                                     # β = 0.95
eps = t * np.sqrt(P_mc * (1 - P_mc) / N)
P_exact = p1 * (1 - (1 - p2 * p3) ** 2)      # аналитикалық шешім

print(f"Монте-Карло бағасы:  P* = {P_mc:.4f}")
print(f"Сенімді аралық (β=0.95): [{P_mc - eps:.4f}; {P_mc + eps:.4f}]")
print(f"Аналитикалық мән:    P  = {P_exact:.4f}")
print("Аналитикалық мән аралықта:", P_mc - eps <= P_exact <= P_mc + eps)

# N өскенде баға қалай дәлелденеді
for n in [100, 1000, 10000, 100000]:
    r = rng.random((n, 5))
    ok = (r[:, 0] < p1) & (((r[:, 1] < p2) & (r[:, 2] < p3)) | ((r[:, 3] < p2) & (r[:, 4] < p3)))
    print(f"N = {n:6d}  P* = {ok.mean():.4f}")
