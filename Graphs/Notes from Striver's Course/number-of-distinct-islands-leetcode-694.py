from collections import deque


class Solution:
    def start_bfs(self, row: int, col: int, grid: list[list[int]], visited: list[list[int]], answer: set, q: deque, deltas: list[tuple[int, int]]) -> None:
        visited[row][col] = 1
        candidate = []
        q.append((row, col))
        while q:
            size = len(q)
            for i in range(size):
                row_index, col_index = q.popleft()
                candidate.append((row_index - row, col_index - col))
                for delta_row, delta_col in deltas:
                    next_row = row_index + delta_row
                    next_col = col_index + delta_col
                    if next_row >= 0 and next_row < len(grid) and next_col >= 0 and next_col < len(grid[0]) and grid[next_row][next_col] == 1 and not visited[next_row][next_col]:
                        visited[next_row][next_col] = 1
                        q.append((next_row, next_col))
        print(f"Found candidate: {candidate}")
        answer.add(tuple(candidate))
        
    def count_distinct_islands(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        visited = [[0 for _ in range(n)] for _ in range(m)]
        answer = set()
        q = deque()
        deltas = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1 and not visited[i][j]:
                    self.start_bfs(i, j, grid, visited, answer, q, deltas)

        return len(answer)

if __name__ == "__main__":
    TESTCASES = [
        # 1. No islands — Expected: 0
        [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ],

        # 2. Single cell island — Expected: 1
        [
            [1]
        ],

        # 3. Entire grid is land — Expected: 1
        [
            [1, 1, 1, 1],
            [1, 1, 1, 1],
            [1, 1, 1, 1]
        ],

        # 4. Multiple identical single-cell islands — Expected: 1
        [
            [1, 0, 1, 0, 1],
            [0, 1, 0, 1, 0],
            [1, 0, 1, 0, 1]
        ],

        # 5. Identical islands at different positions — Expected: 1
        [
            [1, 1, 0, 0, 0, 0],
            [1, 0, 0, 0, 1, 1],
            [0, 0, 0, 0, 1, 0],
            [0, 1, 1, 0, 0, 0],
            [0, 1, 0, 0, 0, 0]
        ],

        # 6. Four rotations of an L-shaped island — Expected: 4
        [
            [1, 1, 0, 1, 1, 0, 1, 0, 0, 0, 1],
            [1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1]
        ],

        # 7. Horizontal and vertical islands of equal size — Expected: 2
        [
            [1, 1, 1, 0, 1],
            [0, 0, 0, 0, 1],
            [1, 1, 1, 0, 1]
        ],

        # 8. Negative relative column coordinates — Expected: 1
        [
            [0, 1, 0, 0, 0, 1, 0],
            [1, 1, 1, 0, 1, 1, 1],
            [0, 1, 0, 0, 0, 1, 0]
        ],

        # 9. Island containing another island — Expected: 2
        [
            [1, 1, 1, 1, 1],
            [1, 0, 0, 0, 1],
            [1, 0, 1, 0, 1],
            [1, 0, 0, 0, 1],
            [1, 1, 1, 1, 1]
        ],

        # 10. Mixed shapes, sizes and duplicates — Expected: 5
        [
            [1, 1, 0, 0, 1, 1, 0, 0, 1, 0],
            [1, 1, 0, 0, 1, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 1, 0, 0, 1, 1, 0, 0, 1, 1],
            [1, 0, 0, 0, 1, 1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 0, 1, 0, 1, 1, 0, 0, 1, 0]
        ]
    ]
    EXPECTED = [0, 1, 1, 1, 1, 4, 2, 1, 2, 5]

    solution_obj = Solution()

    for index, (testcase, expected) in enumerate(zip(TESTCASES, EXPECTED)):
        actual = solution_obj.count_distinct_islands(testcase)
        status = "PASS" if actual == expected else "FAIL"
        print(f"Testcase {index + 1}: {status} | Expected: {expected} | Actual: {actual}")