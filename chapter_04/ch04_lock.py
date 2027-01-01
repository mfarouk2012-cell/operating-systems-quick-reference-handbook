from threading import Lock, Thread

lock = Lock()
total = 0

def add():
    global total
    for _ in range(1000):
        with lock:
            total += 1

pool = [Thread(target=add) for _ in range(4)]
for job in pool:
    job.start()
for job in pool:
    job.join()
print(total)
