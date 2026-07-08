class Solution:

    def dfs(self, i, j):
        if self.grid[i][j] == "1":
            self.grid[i][j] = "0"
            if i > 0:
                self.dfs(i-1, j)
            if i < len(self.grid) - 1:
                self.dfs(i+1, j)
            if j > 0:
                self.dfs(i, j-1)
            if j < len(self.grid[0]) - 1:
                self.dfs(i, j+1)
            return True
        else:
            return False



    def numIslands(self, grid: List[List[str]]) -> int:
        ans = 0
        self.grid = grid
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if self.dfs(i,j):
                     ans += 1
                # print(grid) 
        return ans