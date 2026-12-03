class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        n = len(prices)
        dp = [[[-1,-1,-1],[-1,-1,-1]] for i in range(n)]

        return self.solve(0,1,2,prices,dp)


    def solve(self,index,buy,limit,prices,dp):
        if index == len(prices) or limit==0:
            return 0

        if dp[index][buy][limit] != -1:
            return dp[index][buy][limit]

        if buy==1:
            buy_p = -prices[index] + self.solve(index+1 , 0 , limit , prices,dp)         
            not_buy = 0 + self.solve(index+1 , 1 , limit , prices , dp)

            profit = max(buy_p , not_buy)
        else:
            sell = prices[index] + self.solve(index+1 , 1 , limit-1 , prices , dp)
            not_sell = 0 + self.solve(index+1 , 0 , limit , prices , dp)

            profit = max(sell , not_sell)

        dp[index][buy][limit] = profit
        return dp[index][buy][limit]

