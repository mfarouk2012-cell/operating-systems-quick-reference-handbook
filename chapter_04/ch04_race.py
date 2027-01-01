def replay(order):
    value = 0
    local = {}
    for step in order:
        who, op = step
        if op == "r":
            local[who] = value
        else:
            value = local[who] + 1
    return value

race = replay(["Ar","Br","Aw","Bw"])
safe = replay(["Ar","Aw","Br","Bw"])
print(race, safe)
