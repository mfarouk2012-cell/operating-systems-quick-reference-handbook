def average(hit):
    if not 0 <= hit <= 1:
        raise ValueError("probability")
    fast = 1 + 100
    slow = 1 + 100 + 100
    return round(hit*fast + (1-hit)*slow, 2)

for h in (0.98, 0.5):
    print(h, average(h), "ns")
