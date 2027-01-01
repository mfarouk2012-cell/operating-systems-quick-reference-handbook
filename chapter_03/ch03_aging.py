def score(base, waited):
    return base + waited // 3

def winner(waited):
    old = score(2, waited)
    new = score(5, 0)
    return "old" if old >= new else "new"

for t in (0, 6, 9):
    print(t, score(2,t), winner(t))
