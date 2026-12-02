# Лабораторная 10: логика Pilgrim на Python (лаб. 8, вариант 1)
# Узлы Pilgrim: ag (генератор) → key (клапан) → serv (прибор) → term (терминатор)
import heapq, random

random.seed(10)
LAM, T_OBS, T_END = 0.95, 1.0, 100000.0

class Node:
    def __init__(self, name): self.name, self.count = name, 0

ag      = Node("ag: Источник звонков")
serv    = Node("serv: Телефонная линия")
term_ok = Node("term: Поговорили")
term_no = Node("term: Получили отказ")

events = [(random.expovariate(LAM), "arrive")]   # календарь событий
busy = False
busy_time, last = 0.0, 0.0
while events:
    t, kind = heapq.heappop(events)
    if t > T_END: break
    if busy: busy_time += t - last
    last = t
    if kind == "arrive":
        ag.count += 1
        heapq.heappush(events, (t + random.expovariate(LAM), "arrive"))
        if not busy:                     # key: линия свободна?
            busy = True; serv.count += 1
            heapq.heappush(events, (t + random.expovariate(1 / T_OBS), "leave"))
        else:
            term_no.count += 1
    else:                                # leave: обслуживание завершено
        busy = False; term_ok.count += 1

print("Отчёт в стиле Pilgrim (как pilgrim.rep):")
for n in [ag, serv, term_ok, term_no]:
    print(f"  {n.name:26s} транзактов: {n.count}")
print(f"  P_отк  = {term_no.count / ag.count:.4f}   (формула лаб. 8 {LAM/(LAM+1/T_OBS):.4f})")
print(f"  Загрузка = {busy_time / last:.4f}")
