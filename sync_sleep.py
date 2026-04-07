import time

def worker():
    time.sleep(2)

if __name__ == '__main__':
    ts = time.perf_counter()
    for i in range(5):
        worker()

    print(time.perf_counter() - ts)