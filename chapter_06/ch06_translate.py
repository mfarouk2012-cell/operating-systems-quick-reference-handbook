table = {0:5, 1:2, 2:9}

def physical(addr):
    page, offset = divmod(addr, 4096)
    return table[page]*4096 + offset

print(physical(5000))
