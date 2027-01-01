def look(pos, requests):
    down = sorted((t for t in requests
                   if t <= pos), reverse=True)
    up = sorted(t for t in requests if t > pos)
    total = 0
    for t in down + up:
        total += abs(t-pos)
        pos = t
    return total

r = [82,170,43,140,24,16]
print(look(50,r))
