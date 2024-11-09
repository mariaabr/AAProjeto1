# Maria Rafaela Abrunhosa
# Nmec: 107658

import logging
import os
from random import randint, random, choice, sample, seed
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from itertools import combinations, groupby, product


class GraphManager:
	"""
	This class creates graphs that obey the following rules:
		- vertices are 2D points on the XOY plane, with integer valued
		coordinates between 1 and 1000.
		- vertices should neither be coincident nor too close.
		- the number of edges sharing a vertex is randomly determined.
	"""
	def __init__(self):
		self.GRAPH_DIRECTORY = 'graphs/'
		self.SEED = 107658
		
		# grid behind > better plot view
		plt.rc('axes', axisbelow=True)

	def generate(self, num_nodes, edge_percent):
		"""
		Generates a random undirected graph with a specific number of nodes and a
		specific edge percentage according to the max number of edges for n nodes.
		"""
		assert num_nodes > 4, "Can only generate graphs that have more than 4 nodes"
		
		int_positions = True
		if num_nodes > 1000000:
			# logging.info("Positions for graphs that have more than 1000000 nodes are "
		 		# "random since with 2D integer coordinates from 1 to 1000, "
				# "it can only fit 1000000 nodes in the coordinates grid")
			int_positions = False

		seed(self.SEED)

		max_edges = (num_nodes * (num_nodes - 1))/2 # divide by 2 to avoid counting the same edge (A,B) = (B,A)
		num_edges = int(max_edges * edge_percent)
		
		all_possible_edges = list(combinations(range(num_nodes), 2))

		selected_edges = sample(all_possible_edges, num_edges)

		G = nx.Graph()
		G.add_nodes_from(range(num_nodes))

		G.add_edges_from(selected_edges)

		node_positions = nx.spring_layout(G, k=2, scale=4, center=(5,5), seed=self.SEED)
		positions = { node: (int(pos[0]), int(pos[1])) for node, pos in node_positions.items() } #define node positions
		nx.set_node_attributes(G, positions, 'pos')

		# undirected graphs for the given problem
		G = nx.to_undirected(G)

		# logging.info(f"Generated Connected Graph with {num_nodes} vertices and {nx.number_of_edges(G)} edges") # , probability of edges {edge_prob}")

		self.save_graph(G, edge_percent)

		adj_matrix = nx.to_numpy_array(G, dtype = int)
		# print('Adjacency Matrix:', adj_matrix)
		with open (f"{self.GRAPH_DIRECTORY}AdjacencyMatrixGraph_{num_nodes}_percent_{int(edge_percent * 100)}.txt", 'w') as f:
			f.write(str(adj_matrix))
	
		return G


	def show_graph(self, G):
		"""
		Show the graph G created using plot.
		"""

		node_positions = nx.get_node_attributes(G, 'pos')

		fig, ax = plt.subplots()
		fig.set_size_inches(8.5, 8.5)

		nx.draw(G, node_positions, node_color='b',\
			with_labels=True, font_weight='bold', ax=ax,\
			node_size=400, font_size=8)

		if type(node_positions[0][0]) == int:
			plt.axis('on')
			plt.xticks([1,2,3,4,5,6,7,8,9])
			plt.yticks([1,2,3,4,5,6,7,8,9])
			ax.tick_params(left=True, bottom=True, labelleft=True, labelbottom=True)
			plt.grid()
		plt.show()
		plt.clf()
		plt.cla()
		plt.close()


	def save_graph(self, G, p, strategy=None):
		"""
		Saves the graph in a file stored in folder graphs, saves a figure of the graph
		and information about each node and its position.
		The name of the file says the number of vertices and the percent of edges it was according to the max.
		"""

		num_nodes = G.number_of_nodes()

		node_positions = nx.get_node_attributes(G, 'pos')

		fig, ax = plt.subplots()
		fig.set_size_inches(8.5, 8.5)

		nx.draw(G, node_positions, node_color='b',\
			with_labels=True, font_weight='bold', ax=ax,\
			node_size=400, font_size=8)

		if type(node_positions[0][0]) == int:
			plt.axis('on')
			plt.xticks([1,2,3,4,5,6,7,8,9])
			plt.yticks([1,2,3,4,5,6,7,8,9])
			ax.tick_params(left=True, bottom=True, labelleft=True, labelbottom=True)
			plt.grid()
		
		# logging.info("Saving graph to file")

		# if not strategy:
		percent_str = f"{int(p * 100)}" if p is not None else ""

		try:
			plt.savefig(f"{self.GRAPH_DIRECTORY}Graph_{num_nodes}_percent_{percent_str}.png", bbox_inches='tight')
			nx.write_gml(G, f"{self.GRAPH_DIRECTORY}Graph_{num_nodes}_percent_{percent_str}.txt")
		except FileNotFoundError as e:
			logging.info(f"Didn't save a graph with this number of nodes and percentage of edges")
			logging.info(f"Error: {e}")
			
		plt.clf()
		plt.cla()
		plt.close()

	def load_graph(self, num_nodes, edges_percent):
		"""
		Loads a specific graph with n nodes and p edges percent
		from the folder graphs.
		"""

		try:
			# logging.info(f"Retrieving graph from saved files")
			G = nx.read_gml(f"{self.GRAPH_DIRECTORY}Graph_{num_nodes}.txt")
			nodes_to_int = {n:int(n) for n in G.nodes()}
			return nx.relabel_nodes(G, nodes_to_int, copy=True)
		except FileNotFoundError:
			# logging.info(f"Didn't found a graph saved with this number of nodes, generating one instead")
			return self.generate(num_nodes, edges_percent)