from collections import deque

ready = deque(["B"])
pending = {5: ["A"], 8: ["C"]}

def wake(t):
    ready.extend(pending.pop(t, []))
    return list(ready)

before = wake(4)
after = wake(5)
chosen = ready.popleft()
print(before, after, chosen)
