def sizes(refs, w):
    if w < 1:
        raise ValueError("window size")
    return [len(set(refs[max(0,t-w):t]))
            for t in range(1,len(refs)+1)]

r = [1,1,2,3,4,4,4]
a = sizes(r, 3)
print(a)
