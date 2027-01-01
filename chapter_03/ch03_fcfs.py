def schedule(jobs):
    now = 0
    rows = []
    for arrival, burst in sorted(
            jobs, key=lambda job: job[0]):
        start = max(now, arrival)
        now = start + burst
        rows.append((start, now))
    return rows

jobs = [(0,5), (0,3), (0,4)]
slots = schedule(jobs)
print(slots)
