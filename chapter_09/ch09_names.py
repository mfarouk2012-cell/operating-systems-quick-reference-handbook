entries = {"draft":42, "notes":17}
entries["copy"] = entries["draft"]
link = "draft"

def count(ino):
    return list(entries.values()).count(ino)

before = count(42)
del entries["draft"]
print(before, count(42), entries.get(link))
