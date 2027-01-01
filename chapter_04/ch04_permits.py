from threading import BoundedSemaphore

gate = BoundedSemaphore(2)
take = lambda: gate.acquire(blocking=False)
a, b, c = take(), take(), take()
gate.release()
d = take()
gate.release()
gate.release()
print(a, b, c, d)

try:
    gate.release()
except ValueError:
    print("extra release refused")
