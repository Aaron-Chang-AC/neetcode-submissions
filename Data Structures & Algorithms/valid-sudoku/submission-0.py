class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        r = [set([]) for i in range(9)]
        c = [set([]) for j in range(9)]
        g = [[set([]), set([]), set([])] for i in range(3)]

        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in r[i]:
                    return False
                if board[i][j] in c[j]:
                    return False
                if board[i][j] in g[i // 3][j // 3]:
                    return False
                r[i].add(board[i][j])
                c[j].add(board[i][j])
                g[i // 3][j // 3].add(board[i][j])
        return True
