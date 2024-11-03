import logging
import time
from random import seed, shuffle
import numpy as np
import networkx as nx
from matplotlib import colors as mcolors
import itertools as it

class DominationSetCalc:
    """
	This class finds if there is a domination set of a given Graph object with size k, with k = 12.5%, 25%, 50% and 75% of the number of graph vertices.
	"""

    def __init__(self):
        ...
        # nodes = list(G.nodes())
        # edges = list(G.edges())

    def getAdjacencyMatrix(self, G):
        adjMatrix = nx.to_numpy_array(G, dtype = int)
        print('Adjacency Matrix:', adjMatrix)

        return adjMatrix

    def getCombinations(self, G, k):
        
        nodes = list(G.nodes())
        adjMatrix = self.getAdjacencyMatrix(G)
        
        combinations = list(it.combinations(nodes, k)) # search for all combinations of size k from a graph G

        for combination in  combinations:

            if self.verifyDomination(adjMatrix, combination):
                return combination # on of the optimal solutions > TODO: if there are more than one optimal solution, what should we do?

        return "There are no domination sets of size k for graph G"
    
    def verifyDomination(self, adjMatrix, combination):
        
        # adjMatrix = self.getAdjacencyMatrix(G)

        # S = G - combination # S is the set that stores all the nodes of G that are not in the possible domination set

        for i in range(len(adjMatrix)): # len(adjMatrix) is the totla number of nodes graph G has
            if i not in combination:
                adjacentDominant = False
                for j in combination: # for each node in possible domination set
                    if adjMatrix[i][j] == 1:
                        adjacentDominant = True
                        break # dont need to be adjacent to another one, one is good

                if not adjacentDominant:
                    return False # set is not a domination set
        
        return True

    # exhaustive search algorithm
    def exhaustiveSearch(self, G):
        
        # TODO: calculate number of basic operations
        # ...

        # TODO: calculate number of solutions / configurations
        # ...

        start = time.time() # calculate execution time

        nodes = list(G.nodes())

        k = round(len(nodes)*0.125) # k must be an integer not float >> o round passa de 1,625 para 2, é isso que se pretende?
        logging.info(f'graph G with {len(nodes)} nodes has k = {k} with 12.5% of the total number of vertices')

        combination = self.getCombinations(G, k)

        end = time.time() - start

        return str(combination) + " is a domination set of size k for graph G" # TODO: só preciso de retornar sim ou não, não preciso de retornar o conjunto dominante? Na tabela posso colocar apenas 0 (snão é conjunto dominante) ou 1 como resposta encontrada pelos algoritmos?

    # greedy heuristic
    def greedyHeuristic(self, G):

        # TODO: calculate number of basic operations
        # ...

        # TODO: calculate number of solutions / configurations
        # ...

        start = time.time() # calculate execution time
        ...