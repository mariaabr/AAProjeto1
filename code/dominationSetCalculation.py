import logging
import time
from random import seed, shuffle
import numpy as np
import networkx as nx
from matplotlib import colors as mcolors
import itertools as it

# DONE: write a first comment that explains what does each function
# DONE: change function that calculates all possible combinations for a recursive one
# TODO: calculate the number of basic operations, number of solutions/configurations, exec times for ES and GH
# TODO: precision of GH
# TODO: return values YES or NO as 1 or 0

class DominationSetCalc:
    """
	This class finds if there is a domination set of a given Graph object with size k,
    with k = 12.5%, 25%, 50% and 75% of the number of the graph vertices.
	"""

    def __init__(self):
        # nodes = list(G.nodes())
        # edges = list(G.edges())
        ...

    def getAdjacencyMatrix(self, G):
        """
		Gets the adjacency matrix of a graph G.
		"""
        adjMatrix = nx.to_numpy_array(G, dtype = int)
        # print('Adjacency Matrix:', adjMatrix)

        return adjMatrix

    def getCombinations(self, G, k):
        """
        Verifies if a graph G has a domination set with size k.
		Gets all the solutions of size k of the nodes in graph G
        that are domination sets of size k.
		"""
        
        solutions = []
        nodes = list(G.nodes())
        adjMatrix = self.getAdjacencyMatrix(G)
        
        # combinations = list(it.combinations(nodes, k)) # search for all combinations of size k from a graph G

        combinations = self.generateCombinations(0, [], nodes, k)

        for combination in  combinations:

            if self.verifyDomination(adjMatrix, combination):
                solutions.append(combination)
                # return combination # on of the optimal solutions > TODO: if there are more than one optimal solution, what should we do?

        if solutions != []:
            return solutions
        else:
            return "There are no domination sets of size k for graph G" # substitute for value 0
    
    def verifyDomination(self, adjMatrix, combination):
        """
		Verifies the domination of each given combination using the adjacency matrix.
        A domination set D dominates a graph when, all vertices not in that set D, are adjacent
        of, at least, one of the vertices in the domination set D.
        A node dominates itself and its adjacent nodes.
		"""        
        # S = G - combination, S is the set that stores all the nodes of G that are not in the possible domination set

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

    def generateCombinations(self, start, combination, nodes, k, combinations=None):
        """
		Gets all the possible combinations of size k of the nodes
        in graph G, using a recurrence approach
		"""

        if combinations is None:
            combinations = []

        if len(combination) == k:
            # if self.verifyDomination(adjMatrix, combination):
            combinations.append(combination)
            return
        
        
        for i in range(start, len(nodes)):
            self.generateCombinations(i + 1, combination + [nodes[i]], nodes, k, combinations)

        return combinations

    def calculateNodesDegree(self, adjMatrix):
        """
		Calculates the degree of the nodes of graph G.
        The degree of a node is the number of nodes to which it is adjacent.
		"""
        
        degrees = {}

        # sums = np.sum(adjMatrix, axis=1) # sum the number of connections for each node
        # degrees = {node: degree for node, degree in enumerate(sums)}

        for node, row in enumerate(adjMatrix):
            # print("Node: ", node)
            # print("Row: ", row)
            degrees[node] = int(sum(row))

        return degrees
    
    def adjustDomination(self, nodes, adjMatrix, combination):
        """
		In the case of the greedy heuristic, if it doesn't find any solution for a domination set of size k,
        we give it one more chance of finding it.
        Removes the last node of the given combination (in theory, it has a lower degree) and tries another one.
        The new node is tested, for all nodes of undominated nodes we choose the one
        that has more coverage over the others in the set of undominated nodes.
        Coverage means that a node is adjacent to more nodes that the others.
		"""
        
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

        newCombination = set(combination)

        return newCombination

    # exhaustive search algorithm
    def exhaustiveSearch(self, G, probK):
        """
		Executes an exhaustive search check if there is a domination
        set of size k for a given graph G with n nodes.
        Creates and verify all possible combinations of nodes that have size k.
		"""
        
        # TODO: calculate number of basic operations
        # ...

        # TODO: calculate number of solutions / configurations
        # ...

        start = time.time() # calculate execution time
        
        nodes = list(G.nodes())
        k = round(len(nodes)*probK) # k must be an integer not float >> o round passa de 1,625 para 2, é isso que se pretende?
        logging.info(f'graph G with {len(nodes)} nodes has k = {k} with 12.5% of the total number of vertices')

        combination = self.getCombinations(G, k)

        end = time.time() - start

        return str(combination) + f' are domination sets of size {k} for graph G', end # TODO: só preciso de retornar sim ou não, não preciso de retornar o conjunto dominante? Na tabela posso colocar apenas 0 (não é conjunto dominante) ou 1 como resposta encontrada pelos algoritmos?

    # greedy heuristic
    def greedyHeuristic(self, G, probK):
        """
		Apply a greedy heuristic check if there is a domination
        set of size k for a given graph G with n nodes.
        Greddy Heuristic:
            1. Evaluate the vertex degrees.
            2. Pick the vertex with higher degree until the set D reaches the size k.
            3. Verify if the set D is a domination set of G.
                - If YES, we have found a solution.
                - If NOT, we give it one more chance using the function adjustDomination.
            - In this adjustment, we might need to use the adjacency matrix to choose not only
            the higher degree vertex but one that covers the last adjacent vertices so D becomes a domination set.
		"""

        # TODO: calculate number of basic operations
        # ...

        # TODO: calculate number of solutions / configurations
        # ...

        start = time.time() # calculate execution time
        
        combination = set() # possible domination set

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