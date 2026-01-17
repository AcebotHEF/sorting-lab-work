# timer.py
import time

def time_algorithm(algorithm_func, data):
    """Time how long an algorithm takes to execute"""
    start = time.perf_counter()
    algorithm_func(data.copy())
    end = time.perf_counter()
    return (end - start) * 1000  # milliseconds

