# performance_plot.py
import matplotlib.pyplot as plt

def plot_performance(results):
    """Generate a performance line chart comparing algorithms"""
    algorithms = list(set(r[0] for r in results))
    sizes = sorted(set(r[1] for r in results))

    plt.figure(figsize=(10, 6))
    for algo in algorithms:
        algo_times = [r[2] for r in results if r[0] == algo]
        plt.plot(sizes, algo_times, marker='o', label=algo)

    plt.title("Sorting Algorithm Performance")
    plt.xlabel("Dataset Size")
    plt.ylabel("Time (ms)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("algorithm_performance_plot.png")
    plt.show()
