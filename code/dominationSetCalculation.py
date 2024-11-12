import logging
import time
from random import seed, shuffle
import numpy as np
import networkx as nx
from matplotlib import colors as mcolors
import itertools as it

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

        basicOperations = 1 # get the adjacency matrix
        adjMatrix = nx.to_numpy_array(G, dtype = int)

        return adjMatrix, basicOperations

    def getSolution(self, G, k):
        """
        Verifies if a graph G has a domination set with size k.
		Gets all the solutions of size k of the nodes in graph G
        that are domination sets of size k.
		"""
        
        basicOperations = 0
        solutionsTested = 0
        solutions = []
        nodes = list(G.nodes())
        adjMatrix, basicOperationsMatrix = self.getAdjacencyMatrix(G)

        basicOperations += basicOperationsMatrix # count basic operations of adjacency matrix get

        combinations, basicOperationsCombinations = self.generateCombinations(0, [], nodes, k)
        basicOperations += basicOperationsCombinations # count basic operations of getting all possible sombinations of size k

        for combination in  combinations:
            dominantState, basicOperationsDomination = self.verifyDomination(adjMatrix, combination)
            basicOperations += basicOperationsDomination # count basic operations of check set domination
            solutionsTested += 1

            if dominantState:
                solutions.append(combination)

        if solutions != []:
            return 1, solutions, len(solutions), basicOperations, solutionsTested
        else:
            return 0, '-', 0, basicOperations, solutionsTested
    
    def verifyDomination(self, adjMatrix, combination):
        """
		Verifies the domination of each given combination using the adjacency matrix.
        A domination set D dominates a graph when, all vertices not in that set D, are adjacent
        of, at least, one of the vertices in the domination set D.
        A node dominates itself and its adjacent nodes.
		"""        
        # S = G - combination, S is the set that stores all the nodes of G that are not in the possible domination set

        basicOperations = 0

        for i in range(len(adjMatrix)): # len(adjMatrix) is the total number of nodes graph G has
            if i not in combination:
                adjacentDominant = False
                basicOperations += 1

                for j in combination: # for each node in possible domination set
                    basicOperations += 1
                    if adjMatrix[i][j] == 1:
                        adjacentDominant = True
                        break # dont need to be adjacent to another one, one is good

                if not adjacentDominant:
                    basicOperations += 1
                    return False, basicOperations # set is not a domination set
        
        return True, basicOperations

    def generateCombinations(self, start, combination, nodes, k, combinations=None):
        """
		Gets all the possible combinations of size k of the nodes
        in graph G, using a recurrence approach
		"""

        basicOperations = 0
        
        if combinations is None:
            combinations = []

        if len(combination) == k:
            combinations.append(combination)
            basicOperations += 1
            return
        
        
        for i in range(start, len(nodes)):
            basicOperations += 1
            self.generateCombinations(i + 1, combination + [nodes[i]], nodes, k, combinations)

        return combinations, basicOperations

    def calculateNodesDegree(self, adjMatrix):
        """
		Calculates the degree of the nodes of graph G.
        The degree of a node is the number of nodes to which it is adjacent.
		"""
        
        basicOperations = 0
        degrees = {}


        for node, row in enumerate(adjMatrix):
            degrees[node] = int(sum(row))
            basicOperations += 1 + len(row) # add basic operations for each element in row

        return degrees, basicOperations
    
    def adjustDomination(self, nodes, adjMatrix, combination):
        """
		In the case of the greedy heuristic, if it doesn't find any solution for a domination set of size k,
        we give it one more chance of finding it.
        Removes the last node of the given combination (in theory, it has a lower degree) and try another one.
        The new node is tested, for all nodes of undominated nodes we choose the one
        that has more coverage over the others in the set of undominated nodes.
        Coverage means that a node is adjacent to more nodes than the others.
		"""
        
        basicOperations = 0
        combination = list(combination)[:-1] # remove last element of possible domination set using list slicing
        basicOperations += 1 # operation of removing the last node

        dominatedNodes = set()
        for node in combination:            
            dominatedNodes.update({i for i, val in enumerate(adjMatrix[node]) if val == 1}) # store adj nodes of each node in combination set
            basicOperations += 1 + len(adjMatrix[node])
            
        undominatedNodes = nodes - dominatedNodes

        coverageUndominatedNodes = {node: 0 for node in undominatedNodes}
        basicOperations += len(undominatedNodes)
        
        for node in undominatedNodes:
            for i in undominatedNodes:
                if i != node and adjMatrix[node][i] == 1: # new node dominate i > +1 basic operation
                        coverageUndominatedNodes[node] += 1 # > +1 basic operation
                        basicOperations += 2 # 1 for verification and the other one for the increment

        combination.append(max(coverageUndominatedNodes, key=coverageUndominatedNodes.get)) # add the new node with higher domination coverage
        basicOperations += 1

        return combination, basicOperations

    # exhaustive search algorithm
    def exhaustiveSearch(self, G, k):
        """
		Executes an exhaustive search to check if there is a domination
        set of size k for a given graph G with n nodes.
        Creates and verify all possible combinations of nodes that have size k.
		"""
        
        # calculate number of basic operations
        basicOperations = 0

        # calculate number of solutions / configurations tested
        solutionsTested = 0
        solutionsFound = 0
        
        # logging.info(f'graph G with {len(nodes)} nodes has k = {k} with {edgesProb*100}% of the total number of vertices')

        binary, solution, solutionsFound, basicOperationsCombinations, solutionsTestedCombinations = self.getSolution(G, k)
        basicOperations += basicOperationsCombinations
        solutionsTested += solutionsTestedCombinations

        return binary, solution, basicOperations, solutionsTested, solutionsFound

    # greedy heuristic
    def greedyHeuristic(self, G, nodes, k):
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

        # calculate number of basic operations
        basicOperations = 0

        # calculate number of solutions / configurations
        solutionsTested = 0
        
        combination = set() # possible domination set

        adjMatrix, basicOperationsMatrix = self.getAdjacencyMatrix(G)
        basicOperations += basicOperationsMatrix

        degrees, basicOperationsDegrees = self.calculateNodesDegree(adjMatrix)
        basicOperations += basicOperationsDegrees

        sortedDegrees = sorted(degrees.items(), key=lambda item: item[1], reverse=True)

        for node, degree in sortedDegrees:
            if len(combination) < k:
                combination.add(node)
                basicOperations +=1

            else:
                break
        
        dominantState, basicOperationsDomination = self.verifyDomination(adjMatrix, combination)
        basicOperations += basicOperationsDomination # count basic operations of check set domination
        solutionsTested += 1

        if dominantState:
                solution = 1, combination, basicOperations, solutionsTested
        else:
            newCombination, basicOperationsAdjust = self.adjustDomination(nodes, adjMatrix, combination)
            basicOperations += basicOperationsAdjust
            
            dominantState, basicOperationsDomination = self.verifyDomination(adjMatrix, newCombination)
            basicOperations += basicOperationsDomination
            solutionsTested += 1
            
            if dominantState:
                solution = 1, newCombination, basicOperations, solutionsTested
            else:
                solution = 0, '-', basicOperations, solutionsTested
        
        return solution