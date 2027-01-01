def stuck(free, jobs):
    left = jobs.copy()
    while left:
        for name, (held, need) in left.items():
            if need <= free:
                free += held
                del left[name]
                break
        else:
            break
    return sorted(left)

jobs = {"A":(1,1), "B":(1,1)}
print(stuck(0,jobs), stuck(1,jobs))
