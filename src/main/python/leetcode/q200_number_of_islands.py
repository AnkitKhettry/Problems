class Solution(object):

    def numIslands(self, grid):
        from collections import deque
        num_islands = 0
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        num_rows = len(grid)
        num_cols = len(grid[0])

        for i in range(num_rows):
            for j in range(num_cols):

                if grid[i][j] == '1':
                    num_islands += 1
                    dq = deque()    # Breadth first search
                    dq.append((i, j))
                    grid[i][j] = 0  # Marking as visited

                    while dq:
                        x, y = dq.popleft()
                        for (dx, dy) in directions:
                            if x+dx >= 0 and y+dy >= 0 and x+dx < len(grid) and y+dy < len(grid[x]) and grid[x+dx][y+dy]=='1':
                                 dq.append((x+dx, y+dy))
                                 grid[x+dx][y+dy] = 0 #Marking as visited

        return num_islands


if __name__ == "__main__":
    assert Solution().numIslands(
        [
            ["1","1","0","0","0"],
            ["1","1","0","0","0"],
            ["0","0","1","0","0"],
            ["0","0","0","1","1"]
        ]) == 3
    assert(Solution().numIslands([
        ["1", "1", "1", "1", "1", "0", "1", "1", "1", "1"],
        ["1", "0", "1", "0", "1", "1", "1", "1", "1", "1"],
        ["0", "1", "1", "1", "0", "1", "1", "1", "1", "1"],
        ["1", "1", "0", "1", "1", "0", "0", "0", "0", "1"],
        ["1", "0", "1", "0", "1", "0", "0", "1", "0", "1"],
        ["1", "0", "0", "1", "1", "1", "0", "1", "0", "0"],
        ["0", "0", "1", "0", "0", "1", "1", "1", "1", "0"],
        ["1", "0", "1", "1", "1", "0", "0", "1", "1", "1"],
        ["1", "1", "1", "1", "1", "1", "1", "1", "0", "1"],
        ["1", "0", "1", "1", "1", "1", "1", "1", "1", "0"]
    ])) == 2
