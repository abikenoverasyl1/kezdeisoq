# Лабораторная 6: метод Монте-Карло (вариант 1: истребитель с двумя ракетами)
import numpy as np

# ---- вероятности (подставь значения преподавателя) ----
p1 = 0.8    # истребитель выходит на позицию атаки
p2 = 0.6    # ракета попадает в окрестность цели
p3 = 0.7    # ракета в окрестности поражает цель
N  = 10000  # число опытов
rng = np.random.default_rng(2026)

hits = 0
for _ in range(N):
    if rng.random() < p1:                    # вышел на позицию?
        destroyed = False
        for _rocket in range(2):             # две ракеты, независимо
            if rng.random() < p2 and rng.random() < p3:
                destroyed = True
        if destroyed:
            hits += 1

P_mc = hits / N
t = 1.96                                     # β = 0.95
eps = t * np.sqrt(P_mc * (1 - P_mc) / N)
P_exact = p1 * (1 - (1 - p2 * p3) ** 2)      # аналитическое решение

print(f"Оценка Монте-Карло:  P* = {P_mc:.4f}")
print(f"Доверительный интервал (β=0.95): [{P_mc - eps:.4f}; {P_mc + eps:.4f}]")
print(f"Аналитическое значение: P  = {P_exact:.4f}")
print("Аналитическое значение в интервале:", P_mc - eps <= P_exact <= P_mc + eps)

# Как уточняется оценка с ростом N
for n in [100, 1000, 10000, 100000]:
    r = rng.random((n, 5))
    ok = (r[:, 0] < p1) & (((r[:, 1] < p2) & (r[:, 2] < p3)) | ((r[:, 3] < p2) & (r[:, 4] < p3)))
    print(f"N = {n:6d}  P* = {ok.mean():.4f}")
