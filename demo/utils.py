import time

def measure(fn):
    def wrapper(*args, **kwargs):
        start = time.time()
        result, rows = fn(*args, **kwargs)
        duration = round(time.time() - start, 4)
        return result, rows, duration
    return wrapper
