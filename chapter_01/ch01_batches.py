def calls(size, block):
    if block <= 0 or size < 0:
        raise ValueError("bad size")
    return (size + block - 1) // block

n = calls(1025, 128)
print(n, "calls")
