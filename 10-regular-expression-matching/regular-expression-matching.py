class Solution(object):
    def isMatch(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: bool
        """
        m, n = len(s), len(p)
        memo = {}

        def dp(i, j):
            if (i, j) in memo:
                return memo[(i, j)]

            if j == n:
                ans = (i == m)
            else:
                first_match = i < m and (p[j] == s[i] or p[j] == ".")

                if j + 1 < n and p[j + 1] == "*":
                    # Zero occurrences of p[j]* OR one/more occurrences if first_match
                    ans = dp(i, j + 2) or (first_match and dp(i + 1, j))
                else:
                    ans = first_match and dp(i + 1, j + 1)

            memo[(i, j)] = ans
            return ans

        return dp(0, 0)