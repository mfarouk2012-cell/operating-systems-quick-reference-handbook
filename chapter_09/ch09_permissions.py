def mode(digits):
    if len(digits) != 3 or any(
            c not in "01234567" for c in digits):
        return "invalid"
    result = ""
    for digit in digits:
        for mask, letter in zip((4,2,1),"rwx"):
            result += (letter if int(digit)
                       & mask else "-")
    return result

print(mode("640"), mode("755"))
