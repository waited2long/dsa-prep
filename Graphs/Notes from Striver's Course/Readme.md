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

**Lecture 15: Number of enclaves ([LeetCode 1020](https://leetcode.com/problems/number-of-enclaves/description/))**

Given a binary m x n grid, where 1 represents land and 0 represents sea, count the number of land cells in the grid from which we cannot walk off the boundary of the grid. A move from one cell to another is considered valid only if it is in one of the four directions.  
This is essentially the same problem as the last one. Simply check the boundary of the grid for a land cell, and start a traversal from that land cell if it hasn’t already been visited. In the end, make another pass over the grid and count the land cells that haven’t been visited. This is our answer. The time and space complexity is O(mn), as has been the case for all the grid problems that have utilized BFS or DFS traversal so far in the series. 

**Lecture 16: Number of distinct islands ([LeetCode 694](https://leetcode.com/problems/number-of-distinct-islands/description/) \- Premium)**

You are given an m x n matrix consisting of 1s and 0s, where 0 represents water and 1 represents land. You need to find the number of distinct islands. But what makes an island distinct? Consider the following example:

1 1 0 0 1 1  
1 0 0 0 0 0  
0 0 0 0 0 0  
0 0 0 0 1 1  
0 0 0 0 1 0

This matrix has two distinct islands. This is because the horizontally flipped L shaped island at the top left corner matches the shape of the island at the bottom right, and therefore, only one distinct shape should be counted. The question would be better phrased as: count the total number of distinctly shaped islands in a binary grid. 

Answer: The explanation presented in this lecture highlights something worth noting: for the same input and assuming that our BFS/DFS traversal scripts are written to traverse the four directions in a fixed order, the sequence of nodes visited will always be deterministic. This is an important detail, because it is what we will leverage to identify islands of similar shapes. If we traverse the grid in scanline order, the top-left-most cell of each island will be visited first, and a traversal algorithm will follow a deterministic path. If we consider the top-left-most point of each island (which will definitely be encountered first in scanline order) as a basis point, and translate each cell of the island two dimensionally to (0, 0\) by simply subtracting the basis point’s x and y coordinates from it, and at the same time preserve the traversal order of the cells, we can convert this into a tuple. This tuple can uniquely identify a shape, and can be stored in a set. The length of the set is the final answer. The time complexity is O(m.n) for the traversal \+ another O(mn) to convert the traversal path to a tuple. The space complexity is also O(m.n) for the answer \+ another O(m.n) for the visited array. Details of implementation in attached script.

**Lecture 17: Check if a graph is bipartite using BFS ([LeetCode 785](https://leetcode.com/problems/is-graph-bipartite/description/))**

An undirected graph is considered bipartite if every node in the graph can be colored using two colors in a way that no two neighbors have the same color. Therefore, any acyclic undirected graph is a bipartite graph, since it is possible to travel from one end of the graph to the other whilst assigning different colors to neighbors. For an undirected graph containing cycles, it is considered bipartite if and only if it has no cycles of odd length.   
So far in the series, we have not encountered any method to count the length of a cycle, but checking whether a graph is bipartite can be done using a traversal method. In this lecture, we use BFS, so we need a queue, along with an array to store the color of each node. Remember, we treat every graph as if it were a collection of connected components, and each time we encounter a new connected component, we proceed with BFS traversal by assigning the first encountered node the color 0\. If at any point during the traversal we encounter a neighboring node that is already colored and has the same color as the current node, we return false.  
Turns out, this is the brute force approach for checking whether a graph is bipartite, and the time and complexity are the usual for BFS.

**Lecture 18: Check if a graph is bipartite using DFS ([LeetCode 785](https://leetcode.com/problems/is-graph-bipartite/description/))**

This lecture covers the same topic as the last one, except that we use DFS. Like before, we use an array to store the color of each node. The interesting detail for both BFS and DFS with a colors array is that it doubles as a visited array. If the color is \-1, we consider it unvisited and traverse it. Remember to always consider a graph as a collection of connected components. The time and space complexity are O(V \+ E) and O(V) respectively for DFS, but remember to account for the auxiliary stack space if using recursive DFS.

**Lecture 19: Detect a cycle in a directed graph using DFS**

The DFS approach for detecting a cycle in an undirected graph doesn’t work for directed graphs. Consider the diamond graph below:

0 —\>  1  
\|	\|  
v	v  
2 —\> 3

If we DFS along the path 0 \-\> 2 \-\> 3, mark the nodes as visited, and backtrack and return to 3 from the node 1, we might think that we have found a cycle since 3 is already visited, but we would be WRONG. This is not a cycle, since we cannot traverse back to 0 from 3\. 

To find a cycle in a directed graph, we use two arrays called visited and pathVisited (technically, this can be done using one array, but using two makes the approach explicit and easier to understand during revision). When we travel to a node using DFS, we mark its corresponding index in both visited and pathVisited arrays as 1\. But when we backtrack out of that node back to its parent, we set its index in pathVisited back to 0\. This means that the node has been previously visited, just not in the current path. Consider the diamond graph above, when we travel to 3 along the path {0, 2, 3}, we set visited\[3\] and pathVisited\[3\] to 1, but when we backtrack out, visited\[3\] remains 1, but pathVisited\[3\] is set to 0\. When we return to 3 along the path {0, 1, 3}, we see that 3 has been visited before, but since pathVisited\[3\] is 0, it was not visited before along the current path, and hence it is not a cycle.  
**WE CONSIDER A DIRECTED GRAPH TO CONTAIN A CYCLE IF AND ONLY IF WE ENCOUNTER A TRAVERSABLE NEIGHBOR (VIA DFS) THAT HAS VALUES 1 IN BOTH VISITED AND PATH\_VISITED ARRAYS.** We can then simply return true instead of exploring other potentially unexplored paths. Remember to always traverse a directed graph like we traversed undirected graphs which were sets of multiple connected components. This kind of approach saves us from errors, when for example the first node that we encounter has no outgoing edges. The time and space complexity of detecting a cycle in a graph using DFS is the same as that of DFS, except that the two visited arrays add to the overall space required. Now that this concept is clear, think about how this could be implemented using a single array.

**Lecture 20: Find Eventual Safe States ([LeetCode 802](https://leetcode.com/problems/find-eventual-safe-states/description/))**

You are given a directed graph in the form of an adjacency list. A terminal node in a directed graph is one that has no outgoing edges. A safe node (state) in a graph is a node from which every possible path eventually leads to a terminal node. This also includes terminal nodes themselves. Return a list of safe nodes, sorted in ascending order.   
The definition of a safe node reveals that any node that is part of a cycle or has a path that leads to a cycle cannot be considered as safe. Based on what we’ve learnt so far in the course, we can use DFS for loop detection in directed graphs to solve this problem. We iterate over the nodes of the graph in order and any time we encounter an unvisited node, we start a DFS from it. During traversal, we mark the current node initially as safe, and check all of its neighbors. If any neighbor is already marked unsafe or has already been “path visited”, we mark the current node as unsafe in a separate array. Setting the traversal snippet to return True or False helps us leverage a recursive approach to find unsafe nodes along a path, and helps us mark a node as safe or unsafe simply by checking its immediately accessible neighbors. Since we need to find all safe nodes, we cannot return early like we did for simply checking the existence of a loop.  
The time complexity is O(V \+ E), and the space complexity is O(V), same as that of DFS.

**Lecture 21: Topological Sort using DFS**

Firstly, what is topological sort? Given a Directed Acyclic Graph (DAG), a topologically sorted ordering is a linear ordering of vertices, such that if there is an edge from vertex u to vertex v, u comes before v in the ordering. If this sounds complex, look it up on google. Generating one of potentially many possible topologically sorted orderings of a DAG is straightforward using DFS: just maintain an extra stack or list during DFS, and before exiting a node from the DFS call, add the node to the stack or the list. In the end, popping out all elements from the stack, or reversing the list, represents a valid topologically sorted ordering. Time: O(V \+ E). Space: O(V)

**Lecture 22: Kahn’s Algorithm for Topological Sorting**

Given a directed graph, you can use this algorithm to check for the existence of a cycle, and even generate a valid topologically sorted ordering if the graph is acyclic (a DAG). This is a BFS-style algorithm, so we use a queue. (At this point in the lecture, I was a bit confused about why this algorithm was called BFS style, because my conception of BFS was limited to level-order BFS, where we store the size of a level before processing the nodes of the level. However, level-order BFS just helps us identify the nodes in a level, and produces the exact same result as standard BFS, where we don’t count the number of nodes in a level.) We start by counting the fan-in or indegree of each node in the graph and storing them in an array. We then initialize a queue, and make a pass over the indegree array and add the nodes with indegree 0 to the queue. Then we start a while loop that runs as long as the queue is not empty, and process the nodes in the queue one at a time. The technique used here is something that Striver calls “edge removal”. Each time we process a node, we look at its adjacency list, and reduce the indegree for each of its neighbors by 1\. During this process, if the indegree of a neighbor reaches 0, we add it to the queue. After reducing the fan-in degree of all its reachable neighbors by 1, we add the node to a list that may be called “topo\_order”. This is the final list that stores a valid topologically sorted ordering of the directed graph: and the best part is, if the size of this list is lesser than the number of nodes in the graph, it contains a cycle.

**Lecture 23: Detect a cycle in a directed graph**

From what we’ve learnt so far, there’s two ways to do this: using DFS or BFS. The DFS approach uses two arrays called visited and pathVisited. Refer to the notes from lecture 19\. The BFS approach is Kahn’s algorithm, where the size final array that’s supposed to contain a valid topologically sorted ordering tells us about the existence of a cycle in the graph. If its size is lesser than the number of nodes in the graph, there has to be a cycle.

**Lecture 24: Course Schedule I and II ([LeetCode 207](https://leetcode.com/problems/course-schedule/description/) and [LeetCode 210](https://leetcode.com/problems/course-schedule-ii/))**

Both of these questions are similar, and become almost trivial to solve after learning topological sort. Imagine you absolutely have to take a certain number of courses, but some courses have prerequisites represented as edge pairs, for example: \[A, B\] means you have to take course B before you can take course A. Course Schedule I asks you if it is possible to take all courses and return a boolean answer. Course Schedule II asks you for a valid ordering of courses if it is possible to take all of them, otherwise return an empty array. The key to solving both problems is to identify that the courses and their prerequisites form a directed graph, and all the courses can be taken (all nodes can always be visited in a finite amount of time) if there are no cycles in said graph. Either topological sorting algorithm, DFS or Kahn’s BFS can be used to solve these.

**Lecture 25: Find eventual safe states using BFS:** 

This is a goofy algorithm that I think I have to memorize.  
Refer to the notes from lecture 20 to understand the problem description. The BFS approach to this problem involves thinking about it a little differently. Instead of finding your way from any particular node to a safe node, think about starting from safe nodes and finding your way to other nodes. This requires reversing the edge directions, and if the input is a list of edges, this can be done trivially by constructing the adjacency list the other way around. Simultaneously, construct a fan-in array for each node as is usually done when applying Kahn’s algorithm, but make sure to populate the array with the actual fan-out or outdegree of each node, because we are conceptually reversing the edges such that the actual outdegree of a node becomes its indegree. Then, initialize a queue and proceed with Kahn’s algorithm as usual. The final topo array generated by the algorithm is the list of eventual safe nodes (states) that can be reached from the terminal nodes. Clever, but goofy, and therefore, worth memorizing.

**Lecture 25: Alien Dictionary ([LeetCode 269](https://leetcode.com/problems/alien-dictionary/description/) \- Premium)**

