class Solution(object):
    def longestCommonSubsequence(self, text1, text2):
        """
        :type text1: str
        :type text2: str
        :rtype: int
        """
        n = len(text1)
        m = len(text2)

        # N x M (rows x column)
        dp = [[-1 for i in range(m)] for i in range(n)]

        

        def solve(ind1,ind2):
            if ind1<0 or ind2<0:
                return 0

            if dp[ind1][ind2] != -1:
                return dp[ind1][ind2]    

            matched = 0
            not_matched = 0

            if text1[ind1] == text2[ind2]:
                matched = 1 + solve(ind1-1 , ind2-1)
            else:
                not_matched = 0 + max(solve(ind1-1,ind2) , solve(ind1 , ind2-1))    

            dp[ind1][ind2] = matched + not_matched

            return dp[ind1][ind2]   

        return solve(n-1 , m-1)         