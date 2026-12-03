class Solution(object):
    def maxProfit(self, k, prices):
        """
        :type k: int
        :type prices: List[int]
        :rtype: int
        """
        n = len(prices)
        limit = k

        # dp = N x buy(0/1) x (limit)

        dp = [[[-1 for i in range(limit+1)] for i in range(2)] for i in range(n)]

        # print(dp)

        return self.solve(0,1,limit,dp,prices)

        
    def solve(self,index,buy,limit,dp,prices):
        if index == len(prices):
            return 0
        if limit == 0:
            return 0
        if dp[index][buy][limit] != -1:
            return dp[index][buy][limit]

        if buy == 1:
            buy_p = -prices[index] + self.solve(index+1 , 0 , limit , dp , prices)
            not_buy = 0 + self.solve(index+1 , 1 , limit , dp , prices)

            profit = max(buy_p , not_buy)
        else:
            sell = prices[index] + self.solve(index+1 , 1 , limit-1 , dp , prices)
            not_sell = 0 + self.solve(index+1 , 0 , limit , dp , prices)

            profit = max(sell , not_sell)

        dp[index][buy][limit] = profit

        return dp[index][buy][limit]            