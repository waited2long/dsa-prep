[Playlist link](https://www.youtube.com/watch?v=M3_pLsDdeuU&list=PLgUwDviBIf0oE3gA41TKO2H5bHpPd7fzn)

**Lecture 1: Introduction to Graphs**

Consider the following graph

1 — 2  
\|  
3 — 4

A valid path exists from 1 to 4, and that path is 1 – 3 – 4\.  
1 – 2 – 1 – 3 – 4 is not a valid path, since there is only one edge between 1 and 2\.

The degree of a node in an undirected graph is the number of edges connected to the node.  
In the graph above, the degrees of nodes 1 and 3 are both 2, whereas the degree of node 2 is 1\.  
The “degree of the (undirected) graph”, which is defined as the sum of degrees of all nodes in the graph, is 2 times the number of edges in the graph, since each edge connects 2 nodes. In the graph above, there are three edges, so the degree of the graph is 6\. This can be verified by adding the degrees of each of the nodes, which is 1 \+ 2 \+ 2 \+ 1\.

In a directed graph, nodes have an “indegree” (I thought it was called fan-in) and an “outdegree” (fan-out). 

In both types of graphs, edges can also have weights.

**Lecture 2: Representing Graphs**

A graph may be explicitly presented in LeetCode style questions as a list of edges, e.g. edges \= \[\[1, 2\], \[1,3\], \[3,4\]\].  For ease of traversal, it may be stored in two ways:

1. An adjacency matrix, which is a symmetric matrix of size n^2, where n is the number of nodes in the graph. This is expensive, as it takes O(n^2) space.  
2. An adjacency list, e.g. map \= { 1: \[2, 3\], 2: \[1\], 3: \[1, 4\], 4: \[3\] }. This is a better option, and usually less expensive than an adjacency matrix if there arent’t many edges. The space complexity for an undirected graph is O(E) (2E for undirected, E for directed).

Remember: for an undirected graph, an edge \[2, 1\] represents an edge between 2 and 1, and therefore there is a path from 2 to 1, as well as a path from 1 to 2\.   
However, in a directed graph, this means that there is a directed edge connecting to 2 to 1, and hence, there is a path from 2 to 1, but not from 1 to 2\.  
If the edges have weights, store pairs like (neighboring\_node, edge\_weight) in the adjacency list.

Lecture 3 of striver’s playlist is the same as lecture 2, except it’s Java code instead of C++.  
**Lecture 4: What are connected components?**

It is not necessary for all nodes in a graph to be “attached” as a part of a single component. Consider the following undirected graph:

1 — 2         4 — 7 — 5     8       10  
\|                  \|                     \|  
3                 6                    9

This is still a graph. The components are {1, 2, 3}, {4, 5, 6, 7}, {8, 9}, and {10}. Nodes 2 and 6 are in different components. Finding the components of a graph from a list of edges requires a traversal algorithm like BFS or DFS.

**VERY IMPORTANT: Graph traversal requires a visited set to make sure we don’t run into infinite loops by revisiting a node.**

**Lecture 5: Breadth-First Search (BFS)**

Requires a queue, which is initialized with the starting node. A visited set/array is also required to avoid visiting the same node multiple times. **Make sure to mark a node as visited immediately after placing it into the queue.** This ensures that a node will not be visited multiple times if it is a neighbor of two different nodes.  
For each node, all its neighbors are iterated over, i.e., the number of operations performed for each node is equal to its degree. Therefore, the total number of operations performed in visiting all the nodes of the graph is equal to V (for visiting each node) \+ 2.E (the total for iterating over the neighbors of all nodes), and the time complexity of BFS is O(V \+ E). Since BFS explores all neighbors of a node before moving to the next level, **it can be a better approach than DFS for finding the shortest path in an unweighted graph.**

**Lecture 6: Depth-First Search (DFS)**

Initialize a stack with the starting node, and run a loop which checks if the stack still has any elements. In every loop iteration, pop the top node from the stack and iterate over the node’s neighbors. **If the neighbor is not visited yet, add it to the stack and mark it as visited (like in BFS)**. The time complexity is O(V \+ E) for an undirected graph, because each time a node is processed from the stack, all its neighbors are iterated over. This means that processing all vertices takes V \+ 2.E operations, which is the same as BFS.

**Key Takeaway from BFS and DFS lectures:** It is important to mark a node as visited immediately after placing it into the stack or queue. This prevents the node from being traversed multiple times if it has more than one neighbor.   
Of course, it can be marked as visited once it is popped, but there is a risk of the node being added to the queue or stack multiple times if its neighbors are visited first. This can increase the auxiliary stack space from O(V) to O(V \+ E).

**Lecture 7: Number of Provinces ([LeetCode 547](https://leetcode.com/problems/number-of-provinces/))**

Given an adjacency matrix, count the number of connected components.  
Answer: Iterate over each node, and if the node hasn’t been visited yet, start a BFS or DFS traversal and increment the number of components by 1\. The time complexity is O(V) for iterating over each vertex, and O(V \+ 2.E) for traversing the entire graph, so O(V \+E) overall.  
This can also be solved using Union-Find, which is discussed later in the course.

**Lecture 8: Number of Islands ([LeetCode 200](https://leetcode.com/problems/number-of-islands/description/))**

Given an m x n matrix where 1 represents land and 0 represents water, count the islands.  
Answer: This is basically the same as the previous problem. Just iterate over each cell of the grid and start a BFS or DFS traversal if the cell contains 1 and the index hasn’t been visited yet.  
In this case, a valid neighbor of a land cell is another 4-directionally adjacent cell containing 1\.

**Lecture 9: Flood Fill Algorithm ([LeetCode 733](https://leetcode.com/problems/flood-fill/description/))**

Given an m x n image, a starting pixel, and a replacement color, do a flood fill on the image from the starting pixel to all subsequent 4-directionally adjacent neighboring pixels that have the same color as the starting pixel, and replace their original color with the replacement color.  
Answer: This is like finding a connected component from the starting pixel, and each time a node is visited, its color has to be changed to the replacement color. 

**Lecture 10: Multi-Source BFS \- Rotting Oranges ([LeetCode 994](https://leetcode.com/problems/rotting-oranges/description/))**

Given an m x n array with cells having values 0 representing an empty cell, 1 representing a fresh orange, and 2 representing a rotten orange, find the time it takes to rot all oranges in the grid. In each time step, a rotten orange can rot a fresh orange that is present in a cell above, below, to the left, or to the right. If a fresh orange cannot be reached, return \-1.  
Answer: This is a classic example of Multi-Source BFS, which is a pattern worth knowing. The simplest way to visualize starting BFS from multiple points at the same time, is to imagine that all starting nodes are connected to some imaginary node, and that one step of the BFS algorithm has already occurred and the queue now contains all the starting nodes. This dramatically simplifies the whole idea, and we can simply continue with BFS as usual.   
BFS is a much more intuitive approach than DFS for this problem. The time complexity is O(mn), and the space complexity is also O(mn) because of the queue.

**Lecture 11: Finding a cycle in a graph using BFS**

If you are given a graph with a single component, pick any node to start BFS traversal from. At any point in the traversal, it is necessary to know the previous node from which we arrived. Assuming that the numbering of nodes starts at 0, and we pick 0 as the starting node, we can set the previous node to be \-1 as a placeholder. This means that the queue will store a pair of values in the format (current\_node, previous\_node). The visited array/set used during traversal prevents us from traversing a previously visited node, but here’s where the information about the previous node comes in handy: **WHILE CHECKING THE CURRENT NODE’S NEIGHBORS, IF WE FIND THAT A NEIGHBOR HAS ALREADY BEEN MARKED AS VISITED, AND THE NEIGHBOR IS NOT THE PREVIOUS NODE OF THE CURRENT NODE, WE CAN CONFIRM THE EXISTENCE OF A CYCLE.**  
This is a neat pattern, and if the graph has multiple connected components, we simply traverse the nodes in sequential order, and start this cycle detection algorithm on any node of the connected component if we find that the node hasn’t been visited yet. 

**Lecture 12: Finding a cycle in a graph using DFS**

The approach is identical to using BFS, except that we use a stack or recursion instead of a queue. Like the last lecture, the previous node from which we arrived at the current node has to be tracked. So remember, to find a cycle in a graph, we must keep track of the previous node at any point. The time complexity is the same as DFS, which is O(V \+ E), because DFS takes V \+ 2.E operations to traverse the graph. The space complexity is O(V), because in the worst case, the DFS algorithm traverses a long chain, and if we use recursion, we need to account for auxiliary stack space which is also O(V).

**Lecture 13: Distance of nearest cell with a 1 (Multi-Source BFS)**

Given a binary m x n grid, find the nearest cell containing a 1 for each cell in the grid. In this problem, distance refers to Manhattan distance, which is the absolute difference of row indices summed with the absolute difference of column indices.  
This is just another example of multi-source BFS. Populate the queue with the indices of all 1s in the grid, and mark their distances as 0\. In each step of the BFS, check the four neighbors of the current grid index, and if it is a valid index, add the neighboring index to the queue with the current distance incremented by one. Whenever a value is popped from the queue, update the answer array at the popped index with the distance.   
The time complexity is O(m.n), and so is the space complexity.

**Lecture 14: Surrounded regions ([LeetCode 130](https://leetcode.com/problems/surrounded-regions/description/))**

Given an m x n graph consisting of “X”s and “O”s, (where X represents water and O represents land), surround the regions of “O”s that are completely enclosed by “X”s. The question explicitly specifies that a region is not surrounded if and only if it has at least one cell on the boundary of the grid. Modify the grid in place, by changing surrounded “O”s to “X”s.  
The key observation here is that a component is not surrounded if it has at least one cell on the grid boundary. So we traverse the boundary, and if we find an “O”, we start a traversal from it, and track which cell indices have been visited. Once all components with at least one cell on the boundary of the grid have been traversed using either BFS or DFS, we make another pass over the entire grid. This time, we check if a cell contains “O” but hasn’t been visited during traversal, which means that it can be surrounded, and we set it to “X”. The time complexity of the algorithm is O(mn) because imagine if we traverse the entire grid, and the space complexity is also O(mn) because we need a visited grid of the same size.

