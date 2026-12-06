class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #use a set to track the numbers present 

        #set to track numbers in a row[r]

        #set to track numbers in col[c]

        #set to track numbers in a 3 x 3 board square[(r // 3, c//3 )]


        cols = defaultdict(set)
        rows = defaultdict(set)
        square = defaultdict(set)

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == ".":
                    continue 

                if(board[r][c] in cols[c] or board[r][c] in rows[r] or board[r][c] in square[(r // 3, c // 3)]):
                    return False

                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                square[(r // 3, c //3)].add(board[r][c])

        
        return True 


