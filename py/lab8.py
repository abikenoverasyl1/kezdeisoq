# 8-зертхана: бас тартуы бар бір арналы ЖҚЖ (1-нұсқа: телефон желісі)
import numpy as np

lam = 0.95     # қоңырау ағынының қарқындылығы, 1/мин
t_obs = 1.0    # әңгіменің орташа ұзақтығы, мин
mu = 1 / t_obs
T = 100000     # модельдеу уақыты, мин
rng = np.random.default_rng(8)

# Оқиғалы модельдеу: келесі қоңырау уақыты және желі қашан босайды
t, free_at = 0.0, 0.0
arrived = served = refused = 0
busy_time = 0.0
while True:
    t += rng.exponential(1 / lam)            # келесі қоңырау
    if t > T:
        break
    arrived += 1
    if t >= free_at:                         # желі бос — қызмет көрсетеміз
        s = rng.exponential(t_obs)
        free_at = t + s
        busy_time += s
        served += 1
    else:                                    # бос емес — бас тарту
        refused += 1

P_ref_sim = refused / arrived
Q_sim = served / arrived
A_sim = served / T

# Аналитикалық формулалар (7-тарау)
P0 = mu / (lam + mu)          # желі бос болу ықтималдығы
P_ref = lam / (lam + mu)      # бас тарту ықтималдығы
Q = 1 - P_ref                 # салыстырмалы өткізу қабілеті
A = lam * Q                   # абсолютті өткізу қабілеті

print(f"{'Сипаттама':32s}{'Модель':>10s}{'Формула':>10s}")
print(f"{'Бас тарту ықтималдығы P_отк':32s}{P_ref_sim:10.4f}{P_ref:10.4f}")
print(f"{'Салыстырмалы өткізу қаб. Q':32s}{Q_sim:10.4f}{Q:10.4f}")
print(f"{'Абсолютті өткізу қаб. A, 1/мин':32s}{A_sim:10.4f}{A:10.4f}")
print(f"{'Желінің жүктемесі (бос емес)':32s}{min(busy_time, T)/T:10.4f}{1-P0:10.4f}")
