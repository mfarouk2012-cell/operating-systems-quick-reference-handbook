def cycle(edges, task):
    visited = set()
    while task in edges:
        if task in visited:
            return True
        visited.add(task)
        task = edges[task]
    return False

loop = {"A":"B", "B":"A"}
line = {"A":"B", "B":"C"}
print(cycle(loop,"A"), cycle(line,"A"))
