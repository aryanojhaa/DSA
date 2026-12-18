class Solution:
    def maximalSquare(self, M):
        m, n, ans = len(M), len(M[0]), 0
        ones = [[0]*(n+1) for i in range(m)]
        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):
                ones[i][j] = 1 + ones[i][j+1] if M[i][j] == '1' else 0
        
        def get_max_square_len(row, col):
            all_ones_row_len, sq_len, i, j = min(m-row, n-col), 0, 0, 0
            while i < all_ones_row_len:                
                all_ones_row_len = min(all_ones_row_len, ones[i+row][col])
                sq_len = min(all_ones_row_len, i := i + 1)
            return sq_len
        
        for row in range(m):
            for col in range(n):
                ans = max(ans, get_max_square_len(row, col))
        return ans * ans