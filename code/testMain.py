import sys
import argparse
import logging
import networkx as nx
from generateGraphs import GraphManager
from dominationSetCalculation import DominationSetCalc

class Main:
    def __init__(self, graph_manager, show_graph=False):
        self.graph_manager = graph_manager
        self.show_graph = show_graph

    def run(self, numNodes, probability):
        G = self.graph_manager.load_graph(numNodes, probability)
        
        if G is None:
            G = self.graph_manager.generate(numNodes, probability)
        
        if self.show_graph:
            self.graph_manager.show_graph(G)
        
        domination_calc = DominationSetCalc()
        resultES = domination_calc.exhaustiveSearch(G, 0.125)
        resultGH = domination_calc.greedyHeuristic(G, 0.125)
        
        return resultES, resultGH

if __name__ == "__main__":
    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)

    graph_manager = GraphManager()

    numNodes = 13
    probability = 0.5
    show_graph = True

    main_program = Main(graph_manager, show_graph)

    resultES, resultGH = main_program.run(numNodes, probability)
    
    print("Result exhaustive search:", resultES)
    print("Result greedy heuristic:", resultGH)