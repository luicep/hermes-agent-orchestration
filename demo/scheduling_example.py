"""Independent teaching example. Explicit task labels; no Hermes integration or private source."""
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier, Lock

def run_read_pair():
    barrier, lock = Barrier(2, timeout=5), Lock()
    active = peak = 0
    def worker():
        nonlocal active, peak
        with lock:
            active += 1
            peak = max(peak, active)
        barrier.wait()
        with lock:
            active -= 1
    with ThreadPoolExecutor(max_workers=2) as workers:
        list(workers.map(lambda _: worker(), range(2)))
    return peak

def run_ordered_pair():
    completed = []
    for name in ("first", "second"):
        completed.append(name)
    return completed

if __name__ == "__main__":
    assert run_read_pair() == 2
    print("PASS: two independent synthetic reads overlap")
    assert run_ordered_pair() == ["first", "second"]
    print("PASS: two explicitly ordered synthetic tasks finish in order")
    print("Teaching example only; not a production scheduler or historical test replay.")
