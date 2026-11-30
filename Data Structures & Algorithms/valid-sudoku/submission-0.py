class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        length = len(board)
        table = {}
        for r in range(length):
            record = set()
            for c in range(len(board[r])):
                if (board[r][c] == "."):
                    continue
                elif (board[r][c] in record):
                    return False
                else:
                    record.add(board[r][c])
        for c in range(length):
            record = set()
            for r in range(len(board[c])):
                if (board[r][c] == "."):
                    continue
                elif (board[r][c] in record):
                    return False
                else:
                    record.add(board[r][c])
        for r in range(length):
            rowGroup = r // 3
            for c in range(len(board[r])):
                colGroup = c // 3
                squareId = rowGroup * 3 + colGroup
                if squareId not in table: 
                    table[squareId] = set()
                value = table.get(squareId)
                if (board[r][c] == "."):
                    continue
                elif (board[r][c] in value):
                    return False
                else:
                    value.add(board[r][c])
        return True