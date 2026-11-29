
import numpy as np
import pandas as pd
import networkx as nx


def compute_network_metrics(graph: nx.Graph) -> dict:
    """Compute structural metrics for a correlation graph.

    Returns zeros for empty or edgeless graphs. Uses Louvain communities
    with fixed seed for reproducibility.
    """
    if graph.number_of_nodes() == 0 or graph.number_of_edges() == 0:
        return {
            "density": 0.0,
            "avg_degree": 0.0,
            "max_degree": 0,
            "clustering": 0.0,
            "transitivity": 0.0,
            "modularity": 0.0,
            "assortativity": 0.0,
            "n_components": graph.number_of_nodes(),
        }

    degrees = [d for _, d in graph.degree()]
    communities = nx.community.louvain_communities(graph, seed=42)
    assortativity = nx.degree_assortativity_coefficient(graph)

    return {
        "density": nx.density(graph),
        "avg_degree": float(np.mean(degrees)),
        "max_degree": int(np.max(degrees)),
        "clustering": nx.average_clustering(graph),
        "transitivity": nx.transitivity(graph),
        "modularity": nx.community.modularity(graph, communities),
        "assortativity": 0.0 if np.isnan(assortativity) else assortativity,
        "n_components": nx.number_connected_components(graph),
    }


def _build_window_graphs(windows: dict) -> dict:
    """Internal helper: build one NetworkX graph per correlation window."""
    graphs = {}

    for window_id, payload in windows.items():
        edges = payload["edges"]
        graph = nx.Graph()
        graph.add_nodes_from(payload["matrix"].columns)

        for _, row in edges.iterrows():
            graph.add_edge(
                row["node_a"],
                row["node_b"],
                weight=abs(row["weight"]),
                correlation=row["weight"],
            )

        graphs[window_id] = {
            "timestamp": payload["timestamp"],
            "graph": graph,
        }

    return graphs


def compute_network_metrics_timeseries(windows: dict) -> pd.DataFrame:
    """Build graphs and compute network metrics over time."""
    window_graphs = _build_window_graphs(windows)
    
    metrics = {}
    for window_id, data in window_graphs.items():
        metrics[window_id] = compute_network_metrics(data["graph"])

    metrics_df = pd.DataFrame(metrics).T
    metrics_df.index = pd.to_datetime([window_graphs[j]["timestamp"] for j in metrics_df.index])
    metrics_df.index.name = "timestamp"
    
    return metrics_df.sort_index()