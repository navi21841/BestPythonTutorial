# ============================================================
# TOPIC 20: ASYNCIO — Asynchronous Programming
# ============================================================
# asyncio lets you write concurrent code using async/await.
# Perfect for I/O-bound tasks like API calls, database queries,
# and file operations. Much more efficient than threading for
# many concurrent tasks.
# ============================================================

import asyncio
import time

# ------------------------------------------------------------
# 20.1 BASIC ASYNC/AWAIT
# ------------------------------------------------------------

# Define an async function:
async def say_hello(name, delay):
    print(f"Hello {name} (starting)")
    await asyncio.sleep(delay)  # Non-blocking sleep
    print(f"Hello {name} (done after {delay}s)")

# Run async code:
async def main():
    await say_hello("Alice", 2)
    await say_hello("Bob", 1)

# asyncio.run(main())

# ------------------------------------------------------------
# 20.2 RUNNING TASKS CONCURRENTLY
# ------------------------------------------------------------

async def fetch_data(name, delay):
    print(f"Fetching {name}...")
    await asyncio.sleep(delay)
    print(f"Got {name}")
    return f"Data from {name}"

async def main_concurrent():
    # Sequential (slow):
    # result1 = await fetch_data("API1", 2)
    # result2 = await fetch_data("API2", 2)
    # Total: ~4 seconds

    # Concurrent (fast):
    results = await asyncio.gather(
        fetch_data("API1", 2),
        fetch_data("API2", 2),
        fetch_data("API3", 1),
    )
    # Total: ~2 seconds (runs in parallel)

    print(f"Results: {results}")

# asyncio.run(main_concurrent())

# ------------------------------------------------------------
# 20.3 ASYNC GENERATORS
# ------------------------------------------------------------

async def async_range(n):
    for i in range(n):
        await asyncio.sleep(0.1)
        yield i

async def main_generator():
    async for num in async_range(5):
        print(num)

# asyncio.run(main_generator())

# ------------------------------------------------------------
# 20.4 ASYNC CONTEXT MANAGERS
# ------------------------------------------------------------

class AsyncTimer:
    async def __aenter__(self):
        self.start = time.time()
        return self

    async def __aexit__(self, *args):
        self.elapsed = time.time() - self.start
        print(f"Elapsed: {self.elapsed:.2f}s")

async def main_timer():
    async with AsyncTimer():
        await asyncio.sleep(1)
        print("Work done")

# asyncio.run(main_timer())

# ------------------------------------------------------------
# 20.5 TASKS AND CANCELLATION
# ------------------------------------------------------------

async def long_running():
    try:
        await asyncio.sleep(10)
        return "Completed"
    except asyncio.CancelledError:
        print("Task was cancelled!")
        raise

async def main_cancel():
    task = asyncio.create_task(long_running())

    await asyncio.sleep(1)  # Let it run for 1 second
    task.cancel()            # Cancel it

    try:
        await task
    except asyncio.CancelledError:
        print("Task cancelled successfully")

# asyncio.run(main_cancel())

# ------------------------------------------------------------
# 20.6 SEMAPHORES — Limiting Concurrency
# ------------------------------------------------------------

async def rate_limited_fetch(sem, url):
    async with sem:
        print(f"Fetching {url}")
        await asyncio.sleep(1)
        return f"Data from {url}"

async def main_semaphore():
    sem = asyncio.Semaphore(3)  # Max 3 concurrent tasks

    urls = [f"http://api.example.com/{i}" for i in range(10)]
    tasks = [rate_limited_fetch(sem, url) for url in urls]
    results = await asyncio.gather(*tasks)

    print(f"Fetched {len(results)} URLs")

# asyncio.run(main_semaphore())

# ------------------------------------------------------------
# 20.7 REAL-WORLD EXAMPLE: API Fetcher
# ------------------------------------------------------------

async def fetch_json(url, session):
    """Simulate fetching JSON from a URL."""
    await asyncio.sleep(0.5)  # Simulate network delay
    return {"url": url, "status": 200, "data": "..."}

async def fetch_all(urls):
    """Fetch multiple URLs concurrently."""
    # In real code, use aiohttp:
    # async with aiohttp.ClientSession() as session:
    #     tasks = [fetch_json(url, session) for url in urls]
    #     return await asyncio.gather(*tasks)

    tasks = [fetch_json(url, None) for url in urls]
    return await asyncio.gather(*tasks)

async def main_fetcher():
    urls = [
        "https://api.example.com/users",
        "https://api.example.com/posts",
        "https://api.example.com/comments",
    ]

    start = time.time()
    results = await fetch_all(urls)
    elapsed = time.time() - start

    for result in results:
        print(f"  {result['url']}: {result['status']}")

    print(f"Fetched {len(results)} URLs in {elapsed:.2f}s")

# asyncio.run(main_fetcher())

# ------------------------------------------------------------
# 20.8 THREADING vs ASYNCIO
# ------------------------------------------------------------
# Threading:
# - Good for I/O-bound tasks
# - Uses OS threads
# - GIL limits CPU-bound parallelism
# - Easier to use with existing sync code
#
# asyncio:
# - Good for I/O-bound tasks (many concurrent connections)
# - Single-threaded, cooperative multitasking
# - More efficient for thousands of concurrent tasks
# - Requires async/await throughout the code
#
# Multiprocessing:
# - Good for CPU-bound tasks
# - Uses separate processes
# - True parallelism
# - Higher overhead

# ============================================================
# EXERCISES
# ============================================================

# EXERCISE 1: Async downloader
# Write an async function that downloads multiple files
# concurrently with a maximum of 5 concurrent downloads.

# YOUR CODE HERE:


# EXERCISE 2: Async timeout
# Write a function that runs an async task with a timeout.
# If the task takes too long, return a default value.

# YOUR CODE HERE:
