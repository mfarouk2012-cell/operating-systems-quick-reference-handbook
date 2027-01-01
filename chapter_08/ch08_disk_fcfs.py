def travel(start, requests):
    total = 0
    for track in requests:
        total += abs(start-track)
        start = track
    return total

r = [82,170,43,140,24,16]
print(travel(50,r))
