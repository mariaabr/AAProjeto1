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

    def run(self, numNodes, edgesProbability, kProb, strategy=None):
        G = self.graph_manager.load_graph(numNodes, edgesProbability)
        
        if G is None:
            G = self.graph_manager.generate(numNodes, edgesProbability)
        
        if self.show_graph:
            self.graph_manager.show_graph(G)
        
        dominationCalc = DominationSetCalc()
        
        nodes = set(G.nodes()) # list the nodes of the graph G
        k = round(len(nodes)*kProb)

        if strategy == 'greedy':
            startGH = time.time() # calculate execution time  
            binaryGH, solutionGH, basicOperationsGH, solutionsTestedGH = dominationCalc.greedyHeuristic(G, nodes, k)
            endGH = time.time() - startGH

            return {
            'k': k,
            'binaryGH': binaryGH,
            'solutionGH': solutionGH,
            'basicOperationsGH': basicOperationsGH,
            'solutionsTestedGH': solutionsTestedGH,
            'endGH': endGH
            }
        
        else:

            startES = time.time() # calculate execution time
            binaryES, solutionES, basicOperationsES, solutionsTestedES, solutionsFoundES = dominationCalc.exhaustiveSearch(G, k)
            endES = time.time() - startES

            startGH = time.time() # calculate execution time  
            binaryGH, solutionGH, basicOperationsGH, solutionsTestedGH = dominationCalc.greedyHeuristic(G, nodes, k)
            endGH = time.time() - startGH

            
            return {
                'k': k,
                'binaryES': binaryES,
                'solutionES': solutionES,
                'basicOperationsES': basicOperationsES,
                'solutionsTestedES': solutionsTestedES,
                'solutionsFoundES': solutionsFoundES,
                'endES': endES,
                'binaryGH': binaryGH,
                'solutionGH': solutionGH,
                'basicOperationsGH': basicOperationsGH,
                'solutionsTestedGH': solutionsTestedGH,
                'endGH': endGH
            }

if __name__ == "__main__":
    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)

    graph_manager = GraphManager()

    # numNodes = 13
    # edgesProbability = 0.5

    numNodesES = (5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 23, 25, 27)
    numNodesGH = (5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 23, 25, 27, 30, 40, 50, 75, 85, 100, 200, 400)
    edgesProbability = [0.125, 0.25, 0.5, 0.75] # max number of edges has probability 1
    kProbability = [0.125, 0.25, 0.5, 0.75]
    show_graph = False # no need when we have a automatized main because we need to close the plot show so the program can continue

    correctAnswersGH = 0 # caluclate the number of greddy heuristic correct answers
    totalNumberTests = 0 # total number of instances tested with different numbers of nodes and probabilities from the number of edges and the size k

    resultsES = []
    resultsGH = []

    print("Decision problem: does G have a dominating set with k vertices?\n")
    print("all results in two tables - EXPERIMENTAL ANALYSIS")

    print(f"{'Number of vertices':<20}{'Edges Probability':<18}{'k Probability':<15}{'k':<5}{'Solution ES':<15}{'Number of basic operations ES':<35}{'Number of solutions tested ES':<32}{'Number of solutions found ES':<32}{'Execution time ES':<20}")
    for i in range(len(numNodesES)):
        for j in range(len(edgesProbability)):
            for n in range(len(kProbability)):
                mainProgram = Main(graph_manager, show_graph)

                nodes = numNodesES[i]
                edgeProb = edgesProbability[j]
                kProb = kProbability[n]

                resultsRun = mainProgram.run(nodes, edgeProb, kProb)
                
                # check correct answers of the greedy heuristic
                if resultsRun['binaryGH'] == resultsRun['binaryES']:
                    correctAnswersGH += 1

                totalNumberTests += 1

                print(f"{nodes:<20}{edgeProb:<18}{kProb:<15}{resultsRun['k']:<5}{resultsRun['binaryES']:<15}{resultsRun['basicOperationsES']:<35}{resultsRun['solutionsTestedES']:<32}{resultsRun['solutionsFoundES']:<32}{resultsRun['endES']:<20}")
              
                resultES = [
                    nodes,
                    edgeProb,
                    kProb,
                    resultsRun['k'],
                    resultsRun['binaryES'],
                    resultsRun['basicOperationsES'],
                    resultsRun['solutionsTestedES'],
                    resultsRun['solutionsFoundES'],
                    resultsRun['endES']
                ]

                resultsES.append(resultES)

                if resultsRun['binaryES'] == 1:
                    filename = f'dominatingSets{nodes}nodes{edgeProb}edgesProb{resultsRun['k']}kES.json'
                    jsonFilepath = os.path.join('json', 'jsonSolutionsES', filename)
                    with open(jsonFilepath, 'w') as f:
                        json.dump(resultsRun['solutionES'], f)


    print(f"{'Number of vertices':<20}{'Edges Probability':<18}{'k Probability':<15}{'k':<5}{'Solution GH':<15}{'Number of basic operations GH':<35}{'Number of solutions tested GH':<32}{'Execution time GH':<20}")
    for i in range(len(numNodesGH)):
        for j in range(len(edgesProbability)):
            for n in range(len(kProbability)):
                mainProgram = Main(graph_manager, show_graph)

                nodes = numNodesGH[i]
                edgeProb = edgesProbability[j]
                kProb = kProbability[n]

                resultsRun = mainProgram.run(nodes, edgeProb, kProb, 'greedy')

                print(f"{nodes:<20}{edgeProb:<18}{kProb:<15}{resultsRun['k']:<5}{resultsRun['binaryGH']:<15}{resultsRun['basicOperationsGH']:<35}{resultsRun['solutionsTestedGH']:<32}{resultsRun['endGH']:<20}")
              
                resultGH = [
                    nodes,
                    edgeProb,
                    kProb,
                    resultsRun['k'],
                    resultsRun['binaryGH'],
                    resultsRun['basicOperationsGH'],
                    resultsRun['solutionsTestedGH'],
                    resultsRun['endGH']
                ]

                resultsGH.append(resultGH)

                if resultsRun['binaryGH'] == 1:
                    filename = f'dominatingSets{nodes}nodes{edgeProb}edgesProb{resultsRun['k']}kGH.json'
                    jsonFilepath = os.path.join('json', 'jsonSolutionsGH', filename)
                    with open(jsonFilepath, 'w') as f:
                        json.dump(list(resultsRun['solutionGH']), f)


    # store results in csv files
    csvFilepath = os.path.join('csv', 'dominationSetExperimentalAnalysisES.csv')
    with open(csvFilepath, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Number of vertices', 'Edges Probability', 'k Probability', 'k', 'Solution ES', 'Number of basic operations ES', 'Number of solutions tested ES', 'Number of solutions found ES', 'Execution time ES'])
        writer.writerows(resultsES)

    print("\nResults stored in dominatingSetExperimentalAnalysisES.csv")

    csvFilepath = os.path.join('csv', 'dominationSetExperimentalAnalysisGH.csv')
    with open(csvFilepath, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Number of vertices', 'Edges Probability', 'k Probability', 'k', 'Solution GH', 'Number of basic operations GH', 'Number of solutions tested GH', 'Execution time GH'])
        writer.writerows(resultsGH)

    print("\nResults stored in dominatingSetExperimentalAnalysisGH.csv")

    # calculation of the precision of the greedy heuristic
    # precision formula: number of correct answers / total number of instances tested >> calculate after many tries
    precisionGH = correctAnswersGH/totalNumberTests
    print("\nPrecision of the Greddy Heuristic:", precisionGH*100, "%")

    