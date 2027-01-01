def nearest(pos, requests):
    todo = list(requests)
    steps = []
    distance = 0
    while todo:
        x = min(todo, key=lambda t: abs(t-pos))
        distance += abs(x-pos)
        pos = x
        steps.append(x)
        todo.remove(x)
    return steps, distance

r = [82,170,43,140,24,16]
path, total = nearest(50,r)
print(path, total)
