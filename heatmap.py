import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the Excel data
df = pd.read_excel('algorithm_benchmark.xlsx', sheet_name='Benchmark Results')

# Pivot data to get algorithms as rows, dataset size as columns, values as time
heatmap_data = df.pivot(index='Algorithm', columns='Dataset Size', values='Time (ms)')

# Optional: sort columns for better visual order, or rename as needed
heatmap_data = heatmap_data[sorted(heatmap_data.columns)]

plt.figure(figsize=(14, 7))
sns.heatmap(heatmap_data, annot=True, fmt=".1f", cmap="YlGnBu", linewidths=.5, cbar_kws={'label': 'Time (ms)'})
plt.title("Sorting Algorithm Performance Heatmap")
plt.xlabel("Dataset Size")
plt.ylabel("Algorithm")
plt.tight_layout()

# Show the image
plt.show()

# Save image file for your document
plt.savefig('algorithm_heatmap.png')
