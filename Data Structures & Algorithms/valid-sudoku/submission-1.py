class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        h = [set() for i in range(9)]
        v = [set() for i in range(9)]
        box = [set() for i in range(9)]

        for i in range(len(board)):
            for j in range(len(board[0])):
                
                if board[i][j] != ".":
                    if board[i][j] in h[i]:
                        # print(v,h,box,"h",i,j,board[i][j])
                        return False
                    else:
                        h[i].add(board[i][j])
                    if board[i][j] in v[j]:
                        # print(v,h,box,"v",i,j,board[i][j])
                        return False
                    else:
                        v[j].add(board[i][j])
                    box_num = (3 * (i // 3)) + (j // 3)
                    if board[i][j] in box[box_num]:
                        # print(v,h,box,"b",i,j,board[i][j])
                        return False
                    else:
                        box[box_num].add(board[i][j])
        return True
                    
                    
        