# Advanced Algorithms Project 1
### Dominating set of size k

**Maria Rafaela Abrunhosa 107658**

Deadline -> 12th of november

### Goals of this project
1. Design and test an exhaustive search algorithm to solve a specific graph problem, as well as another method using a greedy heuristic.
2. Perform a formal compuatcional complexity analysis of the developed algorithms.
3. Carry out a sequence of experiments, for successively larger problem instances, to register and analyze:
    - the number of basic operations carried out (1)
    - the execution time (2)
    - the number of solutions/configurations tested (3)
    - the precision of the greedy heuristic used, with the performance ratio Ra (4)
4. Compare the results of the experimental and the formal analysis.
5. Determine the largest graph that can be processed by the computer, without taking to much time (how much is to much time?).
6. Estimeate the execution time that would be required by much larger problem instances.
7. Write a report (8 pages, maximum).

The **graph instances** are represent in the following scenario:
- graph **vertices** as 2D points on the XOY plane, with integer valued coordinates between 1 and 1000
- graph **vertices** should **neither** be **coincident nor too close**
- the number of **edges** sharing a vertex is **randomly determined**

The ideia is to generate successively larger **random graphs** with 4, 5, ..., **n vertices** using the student number as seed.

For each **fixed number of vertices**, generate **graph instances with 12.5%, 25%, 50% and 75%** of the **maximum number of possible edges** for that number of vertices.

To do this, it was used the Python's NetworkX package.

Each graph might be represented by its **adjacency matrix** (or incidence matrix).

### Problem to be resolved in this project - Decision problem number 4 > Dominating set of size k

Given a **graph G** and a **size k** to a dominating set D, it is necessary to have as a **result** of the problem a solution that says if exists a **dominating set of G of size k**.

**Context and definitions**

For a given undirected grah G(V, E), with **n vertices** and **m edges**, does G have a **dominating set with k vertices**?
A **dominating set of G** is a subset D of vertices, such that every vertex not in D is adjacent to, at least, one vertex in D.

A vertex is said to **dominate** itself and each of its neighbors, which means all its adjacent vertices. So, witslides of classesh a dominating set D, every vertex of G is dominated by some vertex in D.

Given:
- a simple graph G with n vertices and m edges
- size k for a dominating set
- a subset of vertices of G of size k, subset D

Then we can create another subset S = G\{D}, which creates a subset with all the vertices of G that are not in D.
That means that **D is a dominating set** if **all vertices of S are adjacent** to, at least, **one** of the **vertices in D**.
The dominating D dominates all the vertices in G. We can also conclude that G is a dominating set but it is not the best solution.

The **cardinality** of a set is equal to the **number of vertices** that are in the **set**.
The **degree** of a vertex is the **number of adjacent vertices** it has.
Each vertex **dominates itself** and their **adjacent vertices**.

## Approaches to resolve this graph problem
### Exhaustive Search Algorithm

In an exhaustive search the aim is to test all possible ways of solving a problem and choose an optimal solution. However, this is not very good in terms of computational complexity and can have huge execution times.

Given a graph G and a size k for D:

1. Create all **possible combinations** of **size k** of vertices of G to form a set D.
2. **Verify** if the set **D** is a **dominating** set of G. This verification can be easy by using the set S = G\{D} to check the adjacencies.
3. Store all the possible dominating sets D.
4. **Choose** the **best solution** or one of the bests.

### Greedy Heuristic

In this case, we cannot always find the optimal solution, sometimes we just get an **approximation**. However, we can **test** later the **precision** of the approximation.
Furthermore, it is an algorithm paradigm that makes locally optimal choices by each step/stage, hoping to reach a global optimum, a good solution. At each step, it also satisfies the constraints.

Given a graph G and a size k for D:

1. **Evaluate** the **vertex degrees**.
2. **Pick** the vertex with **higher degree** until the set **D reaches** the **size k**.
3. **Verify** if the set **D** is a **dominating** set of G.
    - If **YES**, we have found a solution.
    - If **NOT**, we need to change the last vertices added.
4. Maybe, we might need to use the adjacency matrix to choose not only the higher degree vertex but one that covers the last adjacent vertices so D becomes a dominating set.

### Test the project
To test this project it is need to **install** the **requirements.txt** file.

### Bibliography
- classes slides: https://elearning.ua.pt/course/view.php?id=5704
- https://youtu.be/Lg2t1xY6Cbo?si=h7wjd1BNNF5szuTl
- https://youtu.be/wilfM_GNjhA?si=13vKtKl30k1V_QAw
- https://ajc.maths.uq.edu.au/pdf/48/ajc_v48_p175.pdf

- https://www.enjoyalgorithms.com/blog/find-all-combinations-of-k-numbers