saved = {7: 100, 8: 900}
active = 7
pc = 104

def switch(target):
    global active, pc
    saved[active] = pc
    active = target
    pc = saved[target]
    return pc

first = switch(8)
pc += 4
second = switch(7)
print(first, second, saved)
