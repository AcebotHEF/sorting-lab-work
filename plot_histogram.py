import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read the Excel file
filename = 'algorithm_benchmark.xlsx'
df = pd.read_excel(filename, sheet_name='Benchmark Results')

# Prepare data for plotting
algorithms = df['Algorithm'].unique()
sizes = sorted(df['Dataset Size'].unique())
size_labels = ['100', '500', '1k', '5k', '10k', '50k', '100k', '500k', '800k', '1000k']  # adjust labels to match image if necessary

# Generate colors or use specific ones
colors = ['red', 'blue', 'green', 'orange', 'purple', 'brown', 'pink', 'grey']

plt.figure(figsize=(15,8))
bar_width = 0.09
x = np.arange(len(sizes))

for idx, alg in enumerate(algorithms):
    # Get timing data and pad if sizes don't match
    times = [df[(df['Algorithm']==alg) & (df['Dataset Size']==size)]['Time (ms)'].values[0] if len(df[(df['Algorithm']==alg) & (df['Dataset Size']==size)]['Time (ms)'].values)>0 else np.nan for size in sizes]
    plt.bar(x + bar_width*idx, times, width=bar_width, color=colors[idx%len(colors)], label=alg)

plt.yscale('log')
plt.xticks(x + bar_width*len(algorithms)/2, sizes, rotation=45)
plt.xlabel('Array Size')
plt.ylabel('Time (milliseconds - log scale)')
plt.title('Sorting Algorithm Performance Comparison')
plt.legend()
plt.tight_layout()
plt.show()
