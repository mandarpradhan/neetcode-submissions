class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        treasures = set()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    treasures.add((i,j))
        
        dist = 0
        st = list(treasures)
            # print(grid)
        while st:
            # ct = 0
            sz = len(st)
            # print(st)
            for k in range(sz):
                # print(st)
                i,j = st.pop(0)
                # print(st)
                # print(i,j)
                grid[i][j] = min(grid[i][j], dist)
                # print(grid[i][j])
                # print(grid[i-1][j]>0, grid[i+1][j]>0, grid[i][j-1]>0,)
                if i > 0 and grid[i-1][j] == 2147483647:
                    st.append((i-1,j))
                if j > 0 and grid[i][j-1] == 2147483647:
                    st.append((i,j-1))
                if i < len(grid)-1 and grid[i+1][j] == 2147483647:
                    st.append((i+1,j))
                if j < len(grid[0])-1 and grid[i][j+1] == 2147483647:
                    st.append((i,j+1))
            # print(grid)
            dist += 1
            # print(dist)
            # if dist > 5:
            #     break

                


