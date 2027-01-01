from collections import deque

def rr(jobs, q):
    if q <= 0:
        raise ValueError("positive quantum")
    todo = deque(jobs)
    done = {}
    t = 0
    while todo:
        name, left = todo.popleft()
        t += min(left, q)
        if left > q:
            todo.append((name, left-q))
        else:
            done[name] = t
    return done

jobs = [("A",5), ("B",3), ("C",4)]
end = rr(jobs, 2)
print(end)
