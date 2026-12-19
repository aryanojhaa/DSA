class Solution:
    def countBattleships(self, board: list[list[str]]) -> int:
        M, N = len(board), len(board[0])

        count = 0
        for i in range(M):
            for j in range(N):
                # remove every cell that cannot be a head of the ship
                if board[i][j] != "X" or \
                    (i < M-1 and board[i+1][j] == "X") or \
                    (j < N-1 and board[i][j+1] == "X"):
                    continue
                
                count += 1

        return count