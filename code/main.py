import os
import logging
import time
import csv
import json
import networkx as nx
from generateGraphs import GraphManager
from dominationSetCalculation import DominationSetCalc

class Main:
    def __init__(self, graph_manager, show_graph=False):
        self.graph_manager = graph_manager
        self.show_graph = show_graph

    def run(self, numNodes, edgesProbability, kProb):
        G = self.graph_manager.load_graph(numNodes, edgesProbability)
        
        if G is None:
            G = self.graph_manager.generate(numNodes, edgesProbability)
        
        if self.show_graph:
            self.graph_manager.show_graph(G)
        
        dominationCalc = DominationSetCalc()
        
        nodes = set(G.nodes()) # list the nodes of the graph G
        k = round(len(nodes)*kProb)

        startES = time.time() # calculate execution time
        binaryES, solutionES, basicOperationsES, solutionsTestedES, solutionsFoundES = dominationCalc.exhaustiveSearch(G, k)
        endES = time.time() - startES

        startGH = time.time() # calculate execution time  
        binaryGH, solutionGH, basicOperationsGH, solutionsTestedGH = dominationCalc.greedyHeuristic(G, nodes, k)
        endGH = time.time() - startGH
        
        return k, binaryES, solutionES, basicOperationsES, solutionsTestedES, solutionsFoundES, endES, binaryGH, solutionGH, basicOperationsGH, solutionsTestedGH, endGH

if __name__ == "__main__":
    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)

    graph_manager = GraphManager()

    # numNodes = 13
    # edgesProbability = 0.5

    numNodesES = (5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 23, 25, 27)
    numNodesGH = (5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 23, 25, 27, 30, 40, 50, 75, 85, 100)
    edgesProbability = [0.125, 0.25, 0.5, 0.75] # max number of edges has probability 1
    kProbability = [0.125, 0.25, 0.5, 0.75]
    show_graph = False # no need when we have a automatized main because we need to close the plot show so the program can continue

    correctAnswersGH = 0 # caluclate the number of greddy heuristic correct answers
    totalNumberTests = 0 # total number of instances tested with different numbers of nodes and probabilities from the number of edges and the size k

    results = []

    # create dirs if they dont exist
    # os.makedirs('json/jsonSolutionsES', exist_ok=True)
    # os.makedirs('json/jsonSolutionsGH', exist_ok=True)
    # os.makedirs('csv', exist_ok=True)

    print("Decision problem: does G have a dominating set with k vertices?\n")
    print("all results in one table - EXPERIMENTAL ANALYSIS")
    print(f"{'Number of vertices':<20}{'Edges Probability':<18}{'k Probability':<15}{'k':<5}{'Solution ES':<15}{'Solution(s) returned':<45}{'Number of basic operations ES':<35}{'Number of solutions tested ES':<32}{'Number of solutions found ES':<32}{'Execution time ES':<20}{'Solution GH':<15}{'Solution returned':<19}{'Number of basic operations GH':<35}{'Number of solutions tested GH':<32}{'Execution time GH':<20}")
    for i in range(len(numNodes)):
        for j in range(len(edgesProbability)):
            for n in range(len(kProbability)):
                mainProgram = Main(graph_manager, show_graph)

                nodes = numNodes[i]
                edgeProb = edgesProbability[j]
                kProb = kProbability[n]
                # k = round(len(numNodes)*kProb) # k must be an integer not float

                k, binaryES, solutionES, basicOperationsES, solutionsTestedES, solutionsFoundES, endES, binaryGH, solutionGH, basicOperationsGH, solutionsTestedGH, endGH = mainProgram.run(nodes, edgeProb, kProb)
                
                # check correct answers of the greedy heuristic
                if binaryGH == binaryES:
                    correctAnswersGH += 1

                totalNumberTests += 1

                # print("Result exhaustive search:", binaryES, solutionES, basicOperationsES, solutionsTestedES, solutionsFoundES, endES)
                # print("Result greedy heuristic:", binaryGH, solutionGH, basicOperationsGH, solutionsTestedGH, endGH)

                if len(solutionES) > 1:
                    print(f"{nodes:<20}{edgeProb:<18}{kProb:<15}{k:<5}{binaryES:<15}{'too many solutions found':<45}{basicOperationsES:<35}{solutionsTestedES:<32}{solutionsFoundES:<32}{endES:<20}{binaryGH:<15}{str(solutionGH):<19}{basicOperationsGH:<35}{solutionsTestedGH:<32}{endGH:<20}")
                else:
                    print(f"{nodes:<20}{edgeProb:<18}{kProb:<15}{k:<5}{binaryES:<15}{str(solutionES):<45}{basicOperationsES:<35}{solutionsTestedES:<32}{solutionsFoundES:<32}{endES:<20}{binaryGH:<15}{str(solutionGH):<19}{basicOperationsGH:<35}{solutionsTestedGH:<32}{endGH:<20}")

                # store results in CSV
                result = [
                    nodes, 
                    edgeProb, 
                    kProb, 
                    k, 
                    binaryES, 
                    # str(solutionES), 
                    basicOperationsES, 
                    solutionsTestedES, 
                    solutionsFoundES, 
                    endES, 
                    binaryGH, 
                    str(solutionGH), 
                    basicOperationsGH, 
                    solutionsTestedGH, 
                    endGH
                ]

                results.append(result)

                # if there are dominating sets for a specifi graph G with n vertices and some % for the number of edges and size k:
                # store the solutions of the exhaustive search in a json file, too many solutions to be presented on the table
                
                if binaryES == 1:
                    filename = f'dominatingSets{nodes}nodes{edgeProb}edgesProb{k}kES.json'
                    jsonFilepath = os.path.join('json', 'jsonSolutionsES', filename)
                    with open(jsonFilepath, 'w') as f:
                        json.dump(solutionES, f)

                if binaryGH == 1:
                    filename = f'dominatingSets{nodes}nodes{edgeProb}edgesProb{k}kGH.json'
                    jsonFilepath = os.path.join('json', 'jsonSolutionsGH', filename)
                    with open(jsonFilepath, 'w') as f:
                        json.dump(list(solutionGH), f)

    csvFilepath = os.path.join('csv', 'dominationSetExperimentalAnalysis.csv')
    with open(csvFilepath, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Number of vertices', 'Edges Probability', 'k Probability', 'k', 'Solution ES', 'Solution(s) returned', 'Number of basic operations ES', 'Number of solutions tested ES', 'Number of solutions found ES', 'Execution time ES', 'Solution GH', 'Solution returned', 'Number of basic operations GH', 'Number of solutions tested GH', 'Execution time GH'])
        writer.writerows(results)

    print("\nResults stored in dominatingSetExperimentalAnalysis.csv")

    # DONE: calculation of the precision of the greedy heuristic
    # precision formula: number of correct answers / total number of instances tested >> calculate after many tries

    precisionGH = correctAnswersGH/totalNumberTests
    print("\nPrecision of the Greddy Heuristic:", precisionGH*100, "%")