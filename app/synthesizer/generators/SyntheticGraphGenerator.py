import logging
import random
from typing import Any

from matplotlib import pyplot as plt
from matplotlib.figure import Figure
import numpy as np
import networkx as nx

from app.errors.AppFatalError import AppFatalError
from app.utils.LoggerMixin import LoggerMixin


class SyntheticGraphGenerator(LoggerMixin):

    def __init__(self, num_nodes: int, num_edges: int, min_weight : float, max_weight : float, min_cycle_length: int, num_forced_cycles: int = 5,
                 directed: bool = False, seed: int = 42):

        if num_nodes < 2:
            raise AppFatalError("num_nodes must be at least 2.")
        if min_cycle_length < 3:
            raise AppFatalError("min_cycle_length must be at least 3.")
        if num_edges < num_nodes - 1:
            raise AppFatalError(
                f"num_edges ({num_edges}) must be >= num_nodes-1 ({num_nodes - 1}) to allow a connected-spanning structure.")

        self.num_nodes: int = num_nodes
        self.num_edges: int = num_edges
        self.min_weight: float = min_weight
        self.max_weight: float = max_weight
        self.min_cycle_length: int = min_cycle_length
        self.num_forced_cycles: int = num_forced_cycles
        self.directed: bool = directed
        self.seed: int = seed
        self.graph: nx.DiGraph[Any] | nx.Graph[Any] = nx.DiGraph() if directed else nx.Graph()
        self.graph.add_nodes_from(range(self.num_nodes))

    def _add_edge(self, u: int, v: int) -> bool:
        self.log(f"Working in edge : {u} - {v}", logging.DEBUG)
        if u == v or self.graph.has_edge(u, v):
            return False
        self.graph.add_edge(u, v, weight=round(random.uniform(self.min_weight, self.max_weight), 2))
        return True

    def _build_spanning_tree(self) -> None:
        self.log("Base spanning tree generation", logging.INFO)
        nodes = list(range(self.num_nodes))
        random.shuffle(nodes)
        for i in range(1, self.num_nodes):
            self.log(f"Working in spanning tree iteration : {i}", logging.DEBUG)
            parent = nodes[random.randint(0, i - 1)]
            self._add_edge(parent, nodes[i])

    def _plant_cycles(self) -> None:
        self.log("Generating forced cycles", logging.INFO)
        cycles_added = 0
        attempts = 0
        max_attempts = self.num_forced_cycles * 20

        while cycles_added < self.num_forced_cycles and attempts < max_attempts:
            self.log(f"Working in planting cycles -> cycles_added : {cycles_added}, Forced Cycles : {self.num_forced_cycles}, "
                     f"Attempts : {attempts}, Max Attempts {max_attempts}", logging.DEBUG)
            attempts += 1
            cycle_len = random.randint(
                self.min_cycle_length,
                min(self.min_cycle_length + 3, self.num_nodes),
            )
            cycle_nodes = random.sample(range(self.num_nodes), cycle_len)
            added = sum(
                self._add_edge(cycle_nodes[i], cycle_nodes[(i + 1) % cycle_len])
                for i in range(cycle_len)
            )
            if added > 0:
                cycles_added += 1

    def _fill_edges(self) -> None:
        self.log("Filling edges", logging.INFO)
        remaining = self.num_edges - self.graph.number_of_edges()
        max_attempts = remaining * 10
        attempts = 0

        while remaining > 0 and attempts < max_attempts:
            self.log(f"Working in _fill_edges -> Remaining : {remaining}, Attempts : {attempts}, "
                     f"Max Attempts : {max_attempts}", logging.DEBUG)
            attempts += 1
            u, v = random.sample(range(self.num_nodes), 2)
            if self._add_edge(u, v):
                remaining -= 1

    def generate(self) -> nx.Graph | nx.DiGraph:
        self.log("Start generating graph.", logging.INFO)
        random.seed(self.seed)
        np.random.seed(self.seed)

        self.graph.clear()
        self.graph.add_nodes_from(range(self.num_nodes))

        self._build_spanning_tree()
        self._plant_cycles()
        self._fill_edges()
        self.log("End of graph generation.", logging.INFO)

        return self.graph

    def draw(self, title: str | None = None, node_size: int = 255, font_size: int = 10, edge_label_fsize: int = 8, title_fsize = 10) -> Figure:

        fig, ax = plt.subplots(figsize=(10, 7))
        fig.patch.set_facecolor("#0d1117")
        ax.set_facecolor("#0d1117")

        pos = nx.spring_layout(self.graph, seed=self.seed, k=1.5 / np.sqrt(self.num_nodes))

        nx.draw_networkx_edges(
            self.graph, pos, ax=ax,
            edge_color="#4a4e69", alpha=0.6, width=1.2,
            arrows=self.directed,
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