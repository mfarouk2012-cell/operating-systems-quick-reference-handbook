def ask(load, busy, swap, blocked):
    if None in (load,busy,swap,blocked):
        return "need data"
    if swap and blocked:
        return "compare both"
    if swap:
        return "check memory"
    if blocked:
        return "trace waits"
    if load >= 4 and busy >= 90:
        return "check CPU"
    return "sample again"

print(ask(6,20,0,3), ask(7,92,2,1))
