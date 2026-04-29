import threading

buffer = []
size = 3

empty = threading.Semaphore(size)
full = threading.Semaphore(0)
mutex = threading.Semaphore(1)

def producer():
    for i in range(5):
        empty.acquire()
        mutex.acquire()

        buffer.append(i)
        print("Produced:", i, "Buffer:", buffer)

        mutex.release()
        full.release()

def consumer():
    for i in range(5):
        full.acquire()
        mutex.acquire()

        item = buffer.pop(0)
        print("Consumed:", item, "Buffer:", buffer)

        mutex.release()
        empty.release()

t1 = threading.Thread(target=producer)
t2 = threading.Thread(target=consumer)

t1.start()
t2.start()

t1.join()
t2.join()