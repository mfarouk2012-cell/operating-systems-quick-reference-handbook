def snapshot(line):
    fields = line.split()
    avg = tuple(map(float, fields[:3]))
    run, all_tasks = fields[3].split("/")
    return avg, int(run), int(all_tasks)

s = "6.50 3.20 1.10 2/480 9901"
avg, now, tasks = snapshot(s)
print(avg, now, tasks)
