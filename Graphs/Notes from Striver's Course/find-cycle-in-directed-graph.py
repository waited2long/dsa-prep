class Solution:
    def dfs(self, node: int, graph: list[list[int]], visited: list[int], pathVisited: list[int]) -> bool:
        pathVisited[node] = 1
        for neighbor in graph[node]:
            if visited[neighbor] and pathVisited[neighbor]:
                return True
            elif not visited[neighbor]:
                visited[neighbor] = 1
                if self.dfs(neighbor, graph, visited, pathVisited):
                    return True
        pathVisited[node] = 0
        return False
    
    def has_cycle(self, graph: list[list[int]]) -> bool:
        n = len(graph)
        visited = [0 for _ in range(n)]
        pathVisited = [0 for _ in range(n)]

        for node in range(n):
            if not visited[node]:
                visited[node] = 1
                if self.dfs(node, graph, visited, pathVisited):
                    return True

        return False

if __name__ == "__main__":
    TESTCASES = [
        # 1. Single isolated node
        [[]],

        # 2. Multiple isolated nodes
        [[], [], [], []],

        # 3. Single directed edge
        [[1], []],

        # 4. Linear chain
        [[1], [2], [3], [4], []],

        # 5. Simple directed cycle (0 -> 1 -> 2 -> 0)
        [[1], [2], [0]],

        # 6. Self-loop
        [[0]],

        # 7. Two-node cycle
        [[1], [0]],

        # 8. Diamond-shaped DAG (shared descendant)
        [[1, 2], [3], [3], []],

        # 9. Disconnected graph with a cycle in the second component
        [[1], [], [3], [4], [2], []],

        # 10. Cycle deep inside a branching graph (4 -> 5 -> 6 -> 4)
        [[1], [2, 3], [], [4], [5], [6], [4]],
    ]

    EXPECTED = [
        False,
        False,
        False,
        False,
        True,
        True,
        True,
        False,
        True,
        True,
    ]

    solution_obj = Solution()

    for index, (testcase, expected) in enumerate(zip(TESTCASES, EXPECTED)):
        actual = solution_obj.has_cycle(testcase)
        status = "PASS" if actual == expected else "FAIL"
        print(f"Testcase {index + 1}: {status} | Expected: {expected} | Actual: {actual}")