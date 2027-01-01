def order(*keys):
    return sorted(set(keys))

a = order("B","A")
b = order("A","B")
print(a, b)
