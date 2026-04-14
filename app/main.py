import networkx as nx
from matplotlib import pyplot as plt

from app.displayers.GraphDrawer import GraphDrawer
from app.synthesizer.generators.SyntheticGraphGenerator import SyntheticGraphGenerator

generator : SyntheticGraphGenerator = SyntheticGraphGenerator(10, 21,
                                                              0, 100,
                                                              3, 5,
                                                              False, 42)

graph   : nx.DiGraph | nx.Graph = generator.generate()
drawer  : GraphDrawer = GraphDrawer(graph)
generator.draw()
plt.show()
