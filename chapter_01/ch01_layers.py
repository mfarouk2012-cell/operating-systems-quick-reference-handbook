def path(call):
    if call:
        return ["user", "kernel", "user"]
    return ["user"]

a = path(True)
b = path(False)
print(a, b)
