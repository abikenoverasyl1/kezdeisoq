# Лабораторная 8: одноканальная СМО с отказами (вариант 1: телефонная линия)
import numpy as np

lam = 0.95     # интенсивность потока звонков, 1/мин
t_obs = 1.0    # средняя длительность разговора, мин
mu = 1 / t_obs
T = 100000     # время моделирования, мин
rng = np.random.default_rng(8)

# Событийное моделирование: время следующего звонка и момент освобождения линии
t, free_at = 0.0, 0.0
arrived = served = refused = 0
busy_time = 0.0
while True:
    t += rng.exponential(1 / lam)            # следующий звонок
    if t > T:
        break
    arrived += 1
    if t >= free_at:                         # линия свободна — обслуживаем
        s = rng.exponential(t_obs)
        free_at = t + s
        busy_time += s
        served += 1
    else:                                    # занята — отказ
        refused += 1

P_ref_sim = refused / arrived
Q_sim = served / arrived
A_sim = served / T

# Аналитические формулы (глава 7)
P0 = mu / (lam + mu)          # вероятность, что линия свободна
P_ref = lam / (lam + mu)      # вероятность отказа
Q = 1 - P_ref                 # относительная пропускная способность
A = lam * Q                   # абсолютная пропускная способность

print(f"{'Характеристика':32s}{'Модель':>10s}{'Формула':>10s}")
print(f"{'Вероятность отказа P_отк':32s}{P_ref_sim:10.4f}{P_ref:10.4f}")
print(f"{'Относит. пропуск. спос. Q':32s}{Q_sim:10.4f}{Q:10.4f}")
print(f"{'Абсолютн. пропуск. A, 1/мин':32s}{A_sim:10.4f}{A:10.4f}")
print(f"{'Загрузка линии (занята)':32s}{min(busy_time, T)/T:10.4f}{1-P0:10.4f}")
