def scan(pos, requests):
    down = sorted((t for t in requests
                   if t <= pos), reverse=True)
    up = sorted(t for t in requests if t > pos)
    route = down + ([0] if up else []) + up
    total = 0
    for t in route:
        total += abs(t-pos)
        pos = t
    return total

r = [82,170,43,140,24,16]
print(scan(50,r))
