import os
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from collections import defaultdict

facebook_dir = './1-analyze-random-graphs/dataset/facebook'

# ============================================================================
# Option 1: Visualize a single ego-network (recommended for clarity)
# ============================================================================
def visualize_single_ego_network(ego_id='0', layout='spring'):
    """
    Visualize a single ego-network with various layout options.
    
    Parameters:
    - ego_id: the ego network to visualize (e.g., '0', '107', '1684')
    - layout: 'spring', 'circular', 'kamada_kawai', or 'shell'
    """
    filepath = os.path.join(facebook_dir, f'{ego_id}.edges')
    
    # Create graph
    G = nx.Graph()
    
    with open(filepath, 'r') as f:
        for line in f:
            node1, node2 = map(int, line.strip().split())
            G.add_edge(node1, node2)
    
    print(f"Ego Network {ego_id}:")
    print(f"  Nodes: {G.number_of_nodes()}")
    print(f"  Edges: {G.number_of_edges()}")
    print(f"  Density: {nx.density(G):.4f}")
    
    # Choose layout
    if layout == 'spring':
        pos = nx.spring_layout(G, k=0.5, iterations=50, seed=42)
    elif layout == 'circular':
        pos = nx.circular_layout(G)
    elif layout == 'kamada_kawai':
        pos = nx.kamada_kawai_layout(G)
    elif layout == 'shell':
        # Shell layout with ego node in the center
        ego_node = int(ego_id)
        if ego_node in G.nodes():
            shells = [[ego_node], list(set(G.nodes()) - {ego_node})]
        else:
            shells = [list(G.nodes())]
        pos = nx.shell_layout(G, shells)
    else:
        pos = nx.spring_layout(G, k=0.5, iterations=50, seed=42)
    
    # Calculate node sizes based on degree
    node_sizes = [G.degree(node) * 50 + 100 for node in G.nodes()]
    
    # Create figure
    plt.figure(figsize=(14, 10))
    
    # Draw network
    nx.draw_networkx_edges(G, pos, alpha=0.2, width=0.5)
    nx.draw_networkx_nodes(G, pos, node_size=node_sizes, 
                          node_color='lightblue', 
                          edgecolors='darkblue', 
                          linewidths=1.5,
                          alpha=0.9)
    
    # Add labels for high-degree nodes (to avoid clutter)
    high_degree_nodes = {node: node for node in G.nodes() if G.degree(node) > 5}
    nx.draw_networkx_labels(G, pos, high_degree_nodes, font_size=8)
    
    plt.title(f'Facebook Ego-Network {ego_id} ({layout.capitalize()} Layout)', fontsize=16)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(facebook_dir+f'/network_ego_{ego_id}_{layout}.png', dpi=300, bbox_inches='tight')
    plt.show()


# ============================================================================
# Option 2: Visualize combined graph (all ego-networks merged)
# ============================================================================
def visualize_combined_network():
    """Visualize all ego-networks combined into one graph."""
    G = nx.Graph()
    
    for filename in os.listdir(facebook_dir):
        if filename.endswith('.edges'):
            filepath = os.path.join(facebook_dir, filename)
            
            with open(filepath, 'r') as f:
                for line in f:
                    node1, node2 = map(int, line.strip().split())
                    G.add_edge(node1, node2)
    
    print("Combined Network:")
    print(f"  Nodes: {G.number_of_nodes()}")
    print(f"  Edges: {G.number_of_edges()}")
    print(f"  Density: {nx.density(G):.4f}")
    
    # Use spring layout (might take a moment for large graphs)
    print("Computing layout (this may take a minute)...")
    pos = nx.spring_layout(G, k=0.3, iterations=50, seed=42)
    
    # Calculate degrees and colors
    degrees = [G.degree(node) for node in G.nodes()]
    
    # Create figure
    plt.figure(figsize=(16, 12))
    
    # Draw with degree-based coloring
    nx.draw_networkx_edges(G, pos, alpha=0.1, width=0.3)
    nodes = nx.draw_networkx_nodes(G, pos, 
                                   node_size=30,
                                   node_color=degrees,
                                   cmap='YlOrRd',
                                   alpha=0.8)
    
    plt.title('Combined Facebook Network (All Ego-Networks)', fontsize=16)
    plt.colorbar(nodes, label='Node Degree')
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(facebook_dir+'/network_combined.png', dpi=300, bbox_inches='tight')
    plt.show()


# ============================================================================
# Option 3: Compare multiple ego-networks side-by-side
# ============================================================================
def visualize_multiple_ego_networks(num_networks=4):
    """Visualize multiple ego-networks in a grid."""
    ego_files = sorted([f[:-6] for f in os.listdir(facebook_dir) if f.endswith('.edges')])[:num_networks]
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 14))
    axes = axes.flatten()
    
    for idx, ego_id in enumerate(ego_files):
        filepath = os.path.join(facebook_dir, f'{ego_id}.edges')
        G = nx.Graph()
        
        with open(filepath, 'r') as f:
            for line in f:
                node1, node2 = map(int, line.strip().split())
                G.add_edge(node1, node2)
        
        # Layout
        pos = nx.spring_layout(G, k=0.5, iterations=50, seed=42)
        
        # Draw on subplot
        ax = axes[idx]
        node_sizes = [G.degree(node) * 30 + 50 for node in G.nodes()]
        
        nx.draw_networkx_edges(G, pos, ax=ax, alpha=0.2, width=0.5)
        nx.draw_networkx_nodes(G, pos, ax=ax,
                              node_size=node_sizes,
                              node_color='lightblue',
                              edgecolors='darkblue',
                              linewidths=1)
        
        ax.set_title(f'Ego Network {ego_id}\n({G.number_of_nodes()} nodes, {G.number_of_edges()} edges)')
        ax.axis('off')
    
    plt.tight_layout()
    plt.savefig(facebook_dir+'/network_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()


# ============================================================================
# Option 4: Analyze and plot graph statistics
# ============================================================================
def analyze_network_structure():
    """Analyze structural properties of each ego-network."""
    ego_files = sorted([f[:-6] for f in os.listdir(facebook_dir) if f.endswith('.edges')])
    
    stats = {
        'ego_id': [],
        'nodes': [],
        'edges': [],
        'density': [],
        'avg_clustering': [],
        'avg_degree': []
    }
    
    for ego_id in ego_files:
        filepath = os.path.join(facebook_dir, f'{ego_id}.edges')
        G = nx.Graph()
        
        with open(filepath, 'r') as f:
            for line in f:
                node1, node2 = map(int, line.strip().split())
                G.add_edge(node1, node2)
        
        stats['ego_id'].append(ego_id)
        stats['nodes'].append(G.number_of_nodes())
        stats['edges'].append(G.number_of_edges())
        stats['density'].append(nx.density(G))
        stats['avg_clustering'].append(nx.average_clustering(G))
        stats['avg_degree'].append(2 * G.number_of_edges() / G.number_of_nodes() if G.number_of_nodes() > 0 else 0)
    
    # Plot statistics
    fig, axes = plt.subplots(2, 3, figsize=(16, 10))
    
    axes[0, 0].bar(range(len(stats['ego_id'])), stats['nodes'], color='steelblue')
    axes[0, 0].set_title('Number of Nodes')
    axes[0, 0].set_xlabel('Ego ID')
    
    axes[0, 1].bar(range(len(stats['ego_id'])), stats['edges'], color='coral')
    axes[0, 1].set_title('Number of Edges')
    axes[0, 1].set_xlabel('Ego ID')
    
    axes[0, 2].bar(range(len(stats['ego_id'])), stats['density'], color='lightgreen')
    axes[0, 2].set_title('Network Density')
    axes[0, 2].set_xlabel('Ego ID')
    
    axes[1, 0].bar(range(len(stats['ego_id'])), stats['avg_clustering'], color='gold')
    axes[1, 0].set_title('Average Clustering Coefficient')
    axes[1, 0].set_xlabel('Ego ID')
    
    axes[1, 1].bar(range(len(stats['ego_id'])), stats['avg_degree'], color='mediumpurple')
    axes[1, 1].set_title('Average Degree')
    axes[1, 1].set_xlabel('Ego ID')
    
    axes[1, 2].axis('off')
    
    plt.tight_layout()
    plt.savefig(facebook_dir+'/network_statistics.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Print summary
    print("\n" + "="*70)
    print("Network Statistics Summary")
    print("="*70)
    for i, ego_id in enumerate(stats['ego_id']):
        print(f"Ego {ego_id}: {stats['nodes'][i]} nodes, {stats['edges'][i]} edges, "
              f"density={stats['density'][i]:.4f}, clustering={stats['avg_clustering'][i]:.4f}")


if __name__ == '__main__':
    print("Facebook Network Visualization with NetworkX")
    print("=" * 70)
    
    # Uncomment the visualization you want to run:
    
    # Single ego-network with different layouts
    # visualize_single_ego_network(ego_id='0', layout='spring')
    # visualize_single_ego_network(ego_id='0', layout='circular')
    # visualize_single_ego_network(ego_id='0', layout='kamada_kawai')
    
    # Multiple ego-networks side-by-side
    visualize_multiple_ego_networks(num_networks=4)
    
    # Combined network (warning: may be slow for large graphs)
    # visualize_combined_network()
    
    # Network statistics
    analyze_network_structure()
