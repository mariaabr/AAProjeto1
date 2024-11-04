import logging
import time
from random import seed, shuffle
import numpy as np
import networkx as nx
from matplotlib import colors as mcolors
import itertools as it

# TODO: write a first comment that explains what does each function
# TODO: calculate the number of basic operations, number of solutions/configurations, exec times for ES and GH
# TODO: precision of GH
# TODO: return values YES or NO as 1 or 0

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

        for i in range(len(adjMatrix)): # len(adjMatrix) is the total number of nodes graph G has
            if i not in combination:
                adjacentDominant = False
                for j in combination: # for each node in possible domination set
                    if adjMatrix[i][j] == 1:
                        adjacentDominant = True
                        break # dont need to be adjacent to another one, one is good

                if not adjacentDominant:
                    return False # set is not a domination set
        
        return True

    def calculateNodesDegree(self, adjMatrix):
        
        degrees = {}

        # sums = np.sum(adjMatrix, axis=1) # sum the number of connections for each node
        # degrees = {node: degree for node, degree in enumerate(sums)}

        for node, row in enumerate(adjMatrix):
            # print("Node: ", node)
            # print("Row: ", row)
            degrees[node] = sum(row)

        return degrees
    
    def adjustDomination(self, nodes, adjMatrix, combination):
        
        combination = list(combination)[:-1] # remove last element of possible domination set using list slicing

        dominatedNodes = set()
        
        for node in combination:            
            dominatedNodes.update({i for i, val in enumerate(adjMatrix[node]) if val == 1}) # store adj nodes of each node in combination set
            
        undominatedNodes = nodes - dominatedNodes

        coverageUndominatedNodes = {node: 0 for node in undominatedNodes}

        for node in undominatedNodes:
            for i in undominatedNodes:
                if i != node:
                    if adjMatrix[node][i] == 1: # new node dominate i
                        coverageUndominatedNodes[node] += 1

        combination.add(max(coverageUndominatedNodes, key=coverageUndominatedNodes.get)) # add the new node with higher domination coverage

        # maxDominance = 0
        # maxDominanceNode = None

        # for node in undominatedNodes:
        #     dominanceCount = sum(adjMatrix[node][node_in_combination] for node_in_combination in combination)
    
        #     if dominanceCount > maxDominance:
        #         maxDominance = dominanceCount
        #         maxDominanceNode = node
            
        # if maxDominanceNode:
        #     combination.append(maxDominanceNode)

        newCombination = set(combination)

        return newCombination

    # exhaustive search algorithm
    def exhaustiveSearch(self, G, probK):
        
        # TODO: calculate number of basic operations
        # ...

        # TODO: calculate number of solutions / configurations
        # ...

        start = time.time() # calculate execution time

        probK = 0.125
        
        nodes = list(G.nodes())
        k = round(len(nodes)*probK) # k must be an integer not float >> o round passa de 1,625 para 2, é isso que se pretende?
        logging.info(f'graph G with {len(nodes)} nodes has k = {k} with 12.5% of the total number of vertices')

        combination = self.getCombinations(G, k)

        end = time.time() - start

        return str(combination) + " is a domination set of size k for graph G", end # TODO: só preciso de retornar sim ou não, não preciso de retornar o conjunto dominante? Na tabela posso colocar apenas 0 (não é conjunto dominante) ou 1 como resposta encontrada pelos algoritmos?

    # greedy heuristic
    def greedyHeuristic(self, G, probK):

        # TODO: calculate number of basic operations
        # ...

        # TODO: calculate number of solutions / configurations
        # ...

        start = time.time() # calculate execution time
        
        combination = set() # possible domination set
        probK = 0.125

        nodes = list(G.nodes())
        k = round(len(nodes)*probK)

        adjMatrix = self.getAdjacencyMatrix(G)

        degrees = self.calculateNodesDegree(adjMatrix)
        print("Nodes degrees: ", degrees)

        sortedDegrees = sorted(degrees.items(), key=lambda item: item[1], reverse=True)

        for node, degree in sortedDegrees:
            if len(combination) < k:
                combination.add(node)

            else:
                break

        if self.verifyDomination(adjMatrix, combination):
                return combination
        else:
            newCombination = self.adjustDomination(adjMatrix, combination)
            
            if self.verifyDomination(nodes, adjMatrix, newCombination):
                return newCombination

        end = time.time() - start
        
        return "There are no domination sets of size k for graph G"