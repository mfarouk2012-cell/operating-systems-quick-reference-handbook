def clock(refs, n):
    if n < 1:
        raise ValueError("no frames")
    slots = [None]*n
    bits = [0]*n
    hand = misses = 0
    for p in refs:
        if p in slots:
            bits[slots.index(p)] = 1
            continue
        misses += 1
        while bits[hand]:
            bits[hand] = 0
            hand = (hand+1) % n
        slots[hand] = p
        bits[hand] = 1
        hand = (hand+1) % n
    return misses, slots

a = clock([1,2,3,2,4], 2)
print(a)
