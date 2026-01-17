# analyze_results.py
"""
Enhanced performance visualization for sorting algorithm benchmarks.
Uses log-scale for execution time to handle large timing differences.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def plot_performance_from_excel(file_path="algorithm_benchmark.xlsx"):
    """
    Reads the Excel benchmark file and plots algorithm performance
    using a log-scaled Y-axis for better clarity.
    """

    # ✅ Check if file exists
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}. Please ensure the benchmark file exists.")
        return

    # ✅ Load data
    df = pd.read_excel(file_path)

    required_cols = {"Algorithm", "Dataset Size", "Time (ms)"}
    if not required_cols.issubset(df.columns):
        print(f"❌ Missing required columns. Found: {list(df.columns)}")
        return

    # ✅ Sort data for line continuity
    df = df.sort_values(by=["Algorithm", "Dataset Size"])

    # ✅ Setup Seaborn style
    sns.set_theme(style="whitegrid", font_scale=1.2)

    plt.figure(figsize=(13, 7))

    # ✅ Plot with distinct markers and palette
    sns.lineplot(
        data=df,
        x="Dataset Size",
        y="Time (ms)",
        hue="Algorithm",
        marker="o",
        linewidth=2.2,
        palette="tab10"
    )

    # ✅ Make Y-axis logarithmic (major change)
    plt.yscale("log")

    # ✅ Titles & labels
    plt.title("Sorting Algorithm Performance Benchmark (Log Scale)", fontsize=16, weight="bold")
    plt.xlabel("Dataset Size (Number of Elements)", fontsize=12)
    plt.ylabel("Execution Time (ms, log scale)", fontsize=12)

    # ✅ Legend and grid improvements
    plt.legend(title="Algorithm", fontsize=10, loc="upper left", frameon=True)
    plt.grid(True, which="both", linestyle="--", alpha=0.6)

    # ✅ Extended limits beyond data
    plt.xlim(0, max(df["Dataset Size"]) * 1.1)
    plt.ylim(bottom=1, top=max(df["Time (ms)"]) * 1.5)

    # ✅ Save & show
    output_file = "algorithm_benchmark_log_plot.png"
    plt.tight_layout()
    plt.savefig(output_file, dpi=350)
    plt.show()

    print(f"✅ Log-scale performance plot saved as '{output_file}'")

# Run directly
if __name__ == "__main__":
    plot_performance_from_excel()
