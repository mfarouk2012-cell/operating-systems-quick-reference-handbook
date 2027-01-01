def rate(start, end, seconds):
    if seconds <= 0 or end < start:
        return None
    return (end-start) / seconds

swap = rate(10, 70, 30)
io = rate(500, 1400, 30)
print(swap, "pages/s", io, "ops/s")
