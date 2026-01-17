import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load the Excel data
df = pd.read_excel('algorithm_benchmark.xlsx', sheet_name='Benchmark Results')

algorithms = df['Algorithm'].unique()
sizes = sorted(df['Dataset Size'].unique())

size_labels = [str(s//1000)+'k' if s>=1000 else str(s) for s in sizes]  # ['100', '10k', '50k', ...]

x = np.arange(len(sizes))
bar_width = 0.11

plt.figure(figsize=(15,8))

colors = ['#D32F2F', '#1976D2', '#388E3C', '#FBC02D', '#7B1FA2', '#F57C00', '#0288D1']

for i, alg in enumerate(algorithms):
    times = [df[(df['Algorithm']==alg) & (df['Dataset Size']==size)]['Time (ms)'].values[0] 
            if len(df[(df['Algorithm']==alg) & (df['Dataset Size']==size)]['Time (ms)'].values)>0
            else np.nan for size in sizes]
    plt.bar(x + bar_width*i, times, bar_width, label=alg, color=colors[i%len(colors)])

plt.yscale('log')
plt.xticks(x + bar_width * (len(algorithms)/2), size_labels)
plt.xlabel('Array Size')
plt.ylabel('Time (milliseconds, log scale)')
plt.title('Sorting Algorithm Performance Comparison')
plt.legend()
plt.tight_layout()

# Show image
plt.show()

# Save image (for Word document)
plt.savefig('algorithm_performance1.png')

