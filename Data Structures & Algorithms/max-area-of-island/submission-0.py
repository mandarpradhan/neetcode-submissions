class Solution:

    def dfs(self, i, j):
        if self.grid[i][j] == 1:
            self.grid[i][j] = 0
            sz = 0
            if i > 0:
                sz += self.dfs(i-1,j)
            if i < len(self.grid) - 1:
                sz += self.dfs(i+1,j)
            if j > 0:
                sz += self.dfs(i,j-1)
            if j < len(self.grid[0]) - 1:
                sz += self.dfs(i,j+1)
            return 1 + sz
        else:
            return 0


    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ans = 0
        self.grid = grid
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                sz = self.dfs(i,j)
                ans = max(sz, ans)
        return ans
        