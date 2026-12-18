class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp, dpPrev = [0] * n, [0] * n
        for r in range(m):
            for c in range(n):
                if r == 0 or c == 0:
                    dp[c] = 1
                else:
                    dp[c] = dpPrev[c] + dp[c-1]
            dp, dpPrev = dpPrev, dp
        return dpPrev[n-1]
        