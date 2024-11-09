import sys
import argparse
import logging
import networkx as nx
from generateGraphs import GraphManager

class Main:
    def __init__(self):
        self.num_nodes, self.generate, self.show_graph, self.exhaustive = self.check_arguments()
        
        self.graph_manager = GraphManager()

        self.handle_args()

    def usage(self):
        print("Usage: python3 main.py\
            \n\t-h <Shows available arguments>\
            \n\t-n <Number of Nodes for the Graph to be used for any operation: int>\
            \n\t-ge <Generate Graph>\
            \n\t-s <Show plot of graphs>")
        sys.exit()


    def check_arguments(self):
        arg_parser = argparse.ArgumentParser(
            prog="Domination set",
            usage=self.usage
        )
        arg_parser.add_argument('-help', action='store_true')
        arg_parser.add_argument('-num_nodes', nargs=1, type=int, default=[4])
        arg_parser.add_argument('-generate', action='store_true')
        arg_parser.add_argument('-show_graph', action='store_true')
        arg_parser.add_argument('-exhaustive', action='store_true')

        try:
            args = arg_parser.parse_args()
        except:
            self.usage()

        if args.help:
            self.usage()

        return args.num_nodes[0], args.generate, args.show_graph
		
    def handle_args(self):
        G = None
        
        percents = [0.125, 0.25, 0.50, 0.75] # percent of the maximum number of edges for a graph with n vertices

        for p in percents:
            # if self.generate:
            #     G = self.graph_manager.generate(9, p)
            #     if self.show_graph:
            #         self.graph_manager.show_graph(G)
            # if not G:
            #     G = self.graph_manager.load_graph(9, p)

            G = self.graph_manager.load_graph(13, p)

            if G is None:
                G = self.graph_manager.generate(13, p)

            if self.show_graph:
                self.graph_manager.show_graph(G)

            if self.exhaustive:
                self.handle_results(*self.exhaustiveSearch(G, k), "Exhaustive")

if __name__ == "__main__":
	logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)

	main = Main()