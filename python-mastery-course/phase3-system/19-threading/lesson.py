# ============================================================
# TOPIC 19: THREADING — Concurrency Basics
# ============================================================
# Threading lets you run multiple tasks "simultaneously."
# Useful for I/O-bound tasks (network requests, file operations).
# NOT useful for CPU-bound tasks (use multiprocessing instead).
# ============================================================

import threading
import time

# ------------------------------------------------------------
# 19.1 CREATING THREADS
# ------------------------------------------------------------

def worker(name, delay):
    """A simple worker function."""
    print(f"Thread {name} starting")
    time.sleep(delay)
    print(f"Thread {name} finished after {delay}s")

# Create and start threads:
t1 = threading.Thread(target=worker, args=("A", 2))
t2 = threading.Thread(target=worker, args=("B", 1))

t1.start()  # Start thread A
t2.start()  # Start thread B

t1.join()   # Wait for thread A to finish
t2.join()   # Wait for thread B to finish

print("All threads finished")

# ------------------------------------------------------------
# 19.2 THREAD CLASS
# ------------------------------------------------------------

class WorkerThread(threading.Thread):
    def __init__(self, name, delay):
        super().__init__()
        self.name = name
        self.delay = delay

    def run(self):
        """This method runs when the thread starts."""
        print(f"{self.name} starting")
        time.sleep(self.delay)
        print(f"{self.name} finished")

t1 = WorkerThread("Worker-1", 2)
t2 = WorkerThread("Worker-2", 1)

t1.start()
t2.start()
t1.join()
t2.join()

# ------------------------------------------------------------
# 19.3 THREAD SYNCHRONIZATION
# ------------------------------------------------------------
# When threads share data, you need locks to prevent conflicts.

counter = 0
lock = threading.Lock()

def increment(n):
    global counter
    for _ in range(n):
        with lock:  # Only one thread can enter this block at a time
            counter += 1

threads = []
for i in range(5):
    t = threading.Thread(target=increment, args=(100000,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print(f"Counter: {counter}")  # Should be 500000

# ------------------------------------------------------------
# 19.4 THREAD POOL
# ------------------------------------------------------------
from concurrent.futures import ThreadPoolExecutor

def fetch_url(url):
    """Simulate fetching a URL."""
    time.sleep(1)  # Simulate network delay
    return f"Data from {url}"

urls = ["url1", "url2", "url3", "url4", "url5"]

# Using ThreadPoolExecutor:
with ThreadPoolExecutor(max_workers=3) as executor:
    results = list(executor.map(fetch_url, urls))

for result in results:
    print(result)

# ------------------------------------------------------------
# 19.5 PRACTICAL PATTERNS
# ------------------------------------------------------------

# Pattern 1: Background task
class BackgroundTask:
    def __init__(self):
        self._running = False
        self._thread = None

    def start(self):
        self._running = True
        self._thread = threading.Thread(target=self._run)
        self._thread.daemon = True  # Dies when main program exits
        self._thread.start()

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join()

    def _run(self):
        while self._running:
            print("Background task running...")
            time.sleep(1)

# Pattern 2: Producer-Consumer with Queue
import queue

def producer(q, items):
    for item in items:
        q.put(item)
        print(f"Produced: {item}")
        time.sleep(0.5)
    q.put(None)  # Signal to stop

def consumer(q):
    while True:
        item = q.get()
        if item is None:
            break
        print(f"Consumed: {item}")
        time.sleep(1)

q = queue.Queue()
t1 = threading.Thread(target=producer, args=(q, ["A", "B", "C"]))
t2 = threading.Thread(target=consumer, args=(q,))

t1.start()
t2.start()
t1.join()
t2.join()

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Parallel downloader
# Simulate downloading multiple files in parallel using threads.
# Each download takes a random amount of time.

# YOUR CODE HERE:


# EXERCISE 2: Thread-safe counter
# Create a thread-safe counter class with increment, decrement, and get methods.

# YOUR CODE HERE:
