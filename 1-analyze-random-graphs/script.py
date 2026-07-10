import os
import re
from collections import defaultdict
import matplotlib.pyplot as plt
import numpy as np

# Directory containing Facebook data
# Download the dataset from https://snap.stanford.edu/data/egonets-Facebook.html and extract it to the specified directory
facebook_dir = './1-analyze-random-graphs/dataset/facebook'

# Dictionary to store degree counts for each node
degree_count = defaultdict(int)

# Get all unique node IDs and their degrees across all ego-networks
for filename in os.listdir(facebook_dir):
    if filename.endswith('.edges'):
        filepath = os.path.join(facebook_dir, filename)
        
        with open(filepath, 'r') as f:
            for line in f:
                node1, node2 = map(int, line.strip().split())
                degree_count[node1] += 1
                degree_count[node2] += 1

# Extract degree values
degrees = list(degree_count.values())

# Calculate statistics
unique_degrees = sorted(set(degrees))
degree_distribution = {d: degrees.count(d) for d in unique_degrees}

# Create bar plot
plt.figure(figsize=(12, 6))
plt.bar(degree_distribution.keys(), degree_distribution.values(), color='steelblue', edgecolor='black', alpha=0.7)
plt.xlabel('Degree (Number of Connections)', fontsize=12)
plt.ylabel('Number of Nodes', fontsize=12)
plt.title('Degree Distribution of Facebook Network', fontsize=14)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(facebook_dir+'/degree_distribution.png', dpi=300)
plt.show()

# Print statistics
print(f"Total nodes: {len(degree_count)}")
print(f"Total edges: {sum(degrees) // 2}")  # Each edge counted twice
print(f"Min degree: {min(degrees)}")
print(f"Max degree: {max(degrees)}")
print(f"Average degree: {np.mean(degrees):.2f}")
print(f"Median degree: {np.median(degrees):.2f}")