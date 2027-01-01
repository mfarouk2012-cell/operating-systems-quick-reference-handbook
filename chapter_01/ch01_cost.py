def cost(n, block, fee=0.5):
    count = (n + block - 1) // block
    return round(count*fee + n*0.0001, 1)

slow = cost(1024, 1)
fast = cost(1024, 1024)
print(slow, fast, "microseconds")
