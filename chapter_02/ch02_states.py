edges = {
    "new": ["ready"],
    "ready": ["run"],
    "run": ["wait", "ready", "exit"],
    "wait": ["ready"],
    "exit": []
}

def valid(a, b):
    return b in edges[a]

route = "new ready run wait ready".split()
for a, b in zip(route, route[1:]):
    print(a, b, valid(a, b))
