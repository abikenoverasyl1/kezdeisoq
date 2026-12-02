# 10-зертхана: Pilgrim логикасын Python-да қайталау (8-зертхана, 1-нұсқа)
# Pilgrim түйіндері: ag (генератор) → key (клапан) → serv (құрылғы) → term (терминатор)
import heapq, random

random.seed(10)
LAM, T_OBS, T_END = 0.95, 1.0, 100000.0

class Node:
    def __init__(self, name): self.name, self.count = name, 0

ag      = Node("ag: Қоңырау көзі")
serv    = Node("serv: Телефон желісі")
term_ok = Node("term: Сөйлескендер")
term_no = Node("term: Бас тартылғандар")

events = [(random.expovariate(LAM), "arrive")]   # оқиғалар күнтізбесі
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
        if not busy:                     # key: желі бос па?
            busy = True; serv.count += 1
            heapq.heappush(events, (t + random.expovariate(1 / T_OBS), "leave"))
        else:
            term_no.count += 1
    else:                                # leave: қызмет аяқталды
        busy = False; term_ok.count += 1

print("Pilgrim стиліндегі есеп (pilgrim.rep сияқты):")
for n in [ag, serv, term_ok, term_no]:
    print(f"  {n.name:26s} транзакт: {n.count}")
print(f"  P_отк  = {term_no.count / ag.count:.4f}   (8-зертхана формуласы {LAM/(LAM+1/T_OBS):.4f})")
print(f"  Жүктеме = {busy_time / last:.4f}")
