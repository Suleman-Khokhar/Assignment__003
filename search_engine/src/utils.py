# src/utils.py
import time

def now():
    return time.perf_counter()

def format_duration(start, end):
    total = end - start
    seconds = int(total)
    microseconds = int((total - seconds) * 1_000_000)
    return f"{seconds} seconds and {microseconds} microseconds"
