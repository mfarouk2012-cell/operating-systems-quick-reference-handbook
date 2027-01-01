pages = {0:(True,"r"), 1:(False,"rw")}

def access(page, op):
    if page not in pages:
        return "invalid"
    present, rights = pages[page]
    if op not in rights:
        return "denied"
    if not present:
        return "fault"
    return "ok"

print(access(0,"w"), access(1,"r"))
