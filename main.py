# main.py
from sorting_algorithms import algorithms
from data_generator import generate_dataset
from timer import time_algorithm
from system_info import get_system_info
from save_to_excel import save_results_to_excel
from performance_plot import plot_performance

def main():
    print("=== Sorting Algorithm Benchmark System ===\n")

    dataset_sizes = [100, 10000, 50000, 100000, 500000, 800000, 1000000]
    results = []
    system_info = get_system_info()

    print("System Info:")
    for key, value in system_info.items():
        print(f"  {key}: {value}")

    for name, algo_func in algorithms.items():
        print(f"\n⚙️ Testing {name}...")
        for size in dataset_sizes:
            data = generate_dataset(size)
            elapsed_time = time_algorithm(algo_func, data)
            print(f"  Dataset Size: {size:<8} → Time: {elapsed_time:.2f} ms")
            results.append((name, size, elapsed_time))

    # Save to Excel and plot results
    save_results_to_excel(results, system_info)
    plot_performance(results)

if __name__ == "__main__":
    main()
