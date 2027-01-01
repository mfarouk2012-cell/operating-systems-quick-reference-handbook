names = {"log":42}
handles = {3: names["log"]}
blocks = {42:"record"}

def collect(ino):
    if (ino not in names.values()
            and ino not in handles.values()):
        blocks.pop(ino, None)

del names["log"]
collect(42)
saved = blocks[handles[3]]
del handles[3]
collect(42)
print(saved, blocks)
