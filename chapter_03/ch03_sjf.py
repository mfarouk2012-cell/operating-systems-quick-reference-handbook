def sjf(jobs):
    clock = 0
    result = {}
    for name, size in sorted(
            jobs, key=lambda pair: pair[1]):
        result[name] = clock
        clock += size
    return result

wait = sjf([("A",5), ("B",3), ("C",4)])
print(wait, sum(wait.values()) / 3)
