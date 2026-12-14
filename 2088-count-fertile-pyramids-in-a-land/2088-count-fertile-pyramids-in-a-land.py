class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m, n = len(grid), len(grid[0])

        def count(g):
            dp = [[0] * n for _ in range(m)]
            ans = 0

            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if g[i][j] == 1:
                        dp[i][j] = 1

                        if i + 1 < m and 0 < j < n - 1:
                            dp[i][j] += min(
                                dp[i + 1][j - 1],
                                dp[i + 1][j],
                                dp[i + 1][j + 1]
                            )

                        ans += dp[i][j] - 1

            return ans

        return count(grid) + count(grid[::-1])

        