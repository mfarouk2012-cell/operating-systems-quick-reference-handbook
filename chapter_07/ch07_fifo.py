def fifo(refs, limit):
    if limit < 1:
        raise ValueError("no frames")
    frames = []
    faults = 0
    for p in refs:
        if p not in frames:
            faults += 1
            if len(frames) == limit:
                frames.pop(0)
            frames.append(p)
    return faults

r = [1,2,3,4,1,2,5,1,2,3,4,5]
print(fifo(r,3), fifo(r,4))
