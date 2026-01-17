# data_generator.py
import random

def generate_dataset(size):
    """Generate random integer list of given size"""
    return [random.randint(0, 100000) for _ in range(size)]
