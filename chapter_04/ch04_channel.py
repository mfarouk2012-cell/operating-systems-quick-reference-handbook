from queue import Queue
from threading import Thread

q = Queue(maxsize=2)
seen = []

def consume():
    while True:
        item = q.get()
        if item is None:
            return
        seen.append(item * 2)

worker = Thread(target=consume)
worker.start()
for x in [3, 1, 4, None]:
    q.put(x)
worker.join()
print(seen)
