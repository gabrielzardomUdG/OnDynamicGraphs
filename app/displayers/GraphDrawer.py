from typing import Any

import networkx as nx
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.figure import Figure

from app.errors.AppFatalError import AppFatalError


class GraphDrawer:
    def __init__(self, graph : nx.DiGraph | nx.Graph):

        if not isinstance(graph, (nx.DiGraph, nx.Graph)):
            raise AppFatalError(f"Invalid type {type(self.graph).__name__}")

        self.graph: nx.DiGraph | nx.Graph = graph


    def draw(self, title: str | None = None, node_size: int = 255, font_size: int = 10, edge_label_fsize: int = 8, title_fsize = 10, seed : int = 42) -> Figure:

        fig, ax = plt.subplots(figsize=(10, 7))
        fig.patch.set_facecolor("#0d1117")
        ax.set_facecolor("#0d1117")

        pos = nx.spring_layout(self.graph, seed=seed, k=1.5 / np.sqrt(self.graph.number_of_nodes()))

        nx.draw_networkx_edges(
            self.graph, pos, ax=ax,
            edge_color="#4a4e69", alpha=0.6, width=1.2,
            arrows=self.graph.is_directed()
        )

        nx.draw_networkx_nodes(
            self.graph, pos, ax=ax,
            node_color="#457b9d", node_size=node_size,
            linewidths=1.2, edgecolors="#f1faee",
        )

        nx.draw_networkx_labels(
            self.graph, pos, ax=ax,
            font_size=font_size, font_color="#f1faee", font_weight="bold",
        )

        edge_labels = nx.get_edge_attributes(self.graph, "weight")

        nx.draw_networkx_edge_labels(
            self.graph, pos, ax=ax,
            edge_labels = edge_labels,
            font_size   = edge_label_fsize,
            font_color="#a8dadc",
            bbox=dict(alpha=0)
        )

        chart_title = title or (
            f"Synthetic Graph  |  {self.graph.number_of_nodes()} nodes · "
            f"{self.graph.number_of_edges()} edges"
        )
        ax.set_title(chart_title, color="#f1faee", fontsize=title_fsize, pad=12, fontweight="bold")
        ax.axis("off")
        plt.tight_layout()
        return fig