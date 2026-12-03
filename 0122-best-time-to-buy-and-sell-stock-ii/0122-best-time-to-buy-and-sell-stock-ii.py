# class Solution(object):
#     def maxProfit(self, prices):
#         """
#         :type prices: List[int]
#         :rtype: int
#         """
#         n = len(prices)
#         ans = 0
#         for i in range(0,n-1):
#             if prices[i] > prices[i+1]:
#                 continue
#             elif prices[i] < prices[i+1]:
#                 ans += (prices[i+1] - prices[i])     
#         return ans   








# class Solution(object):



#     def maxProfit(self, prices):
#         n = len(prices)
#         dp = [[-1,-1] for i in range(n)]
#         # N x 2 dp => har price par 2 choices 0/1 buy/sell thats why

#         return self.solve(0,1,prices,dp)




#     def solve(self,index,buy,prices,dp):

#         if index==len(prices):
#             return 0

#         if dp[index][buy] != -1:
#             return dp[index][buy]    

#         if buy == 1:    # means mai buy kr skta hu stock either Buy or not_buy
#             buy_p = -prices[index] + self.solve(index+1,0,prices,dp)     # means buy krne par profit gir jata hai isiliye minus and buy ko = 0 cuz holding hai apne paas toh buy nahi kar skte
#             not_buy = 0 + self.solve(index+1,1,prices,dp)      # abhi buy=1 hai means buy nahi kia hai isiliye buy=1 ki next stock mai buy kr skta hu
#             profit = max(buy_p,not_buy)
#         elif buy == 0:      # means buy=0 hai buy kr chuka hu ab sell krna hai... 
#             sell = prices[index] + self.solve(index+1,1,prices,dp)     # sell kr dia positive value deta hai and again ab mai buy kr skta hu isiliye buy=1 kr dia...
#             not_sell = 0 + self.solve(index+1,0,prices,dp)
#             profit = max(sell,not_sell)


#         dp[index][buy] = profit
#         return dp[index][buy]



#         # FOR CLEAN CODE BELOW... 










# class Solution(object):
#     def maxProfit(self, prices):
#             n = len(prices)
#             dp = [[-1,-1] for i in range(n)]
#             # N x 2 dp => har price par 2 choices 0/1 buy/sell thats why

#             return self.solve(0,1,prices,dp)


#     def solve(self,index,buy,prices,dp):

#         if index==len(prices):
#             return 0

#         if dp[index][buy] != -1:
#             return dp[index][buy]

#         if buy==1:
#             buy_p = -prices[index] + self.solve(index+1,0,prices,dp)
#             not_buy = 0 + self.solve(index+1,1,prices,dp)

#             profit = max(buy_p , not_buy)
#         else:
#             sell = prices[index] + self.solve(index+1 , 1 , prices , dp)
#             not_sell = 0 + self.solve(index+1 , 0 , prices , dp)

#             profit = max(sell , not_sell)

#         dp[index][buy] = profit
#         return dp[index][buy]












# WITH TABULATION



class Solution(object):
    def maxProfit(self, prices):
        n = len(prices)
        dp = [[-1,-1] for i in range(n+1)]

        dp[n][0] = 0
        dp[n][1] = 0

        for index in range(n-1 , -1 , -1):
            for buy in range(0,2):
                
                if buy == 1:
                    buy_p = -prices[index] + dp[index+1][0]
                    not_buy = 0 + dp[index+1][1]
                    
                    profit = max(buy_p , not_buy)
                else:
                    sell = prices[index] + dp[index+1][1]
                    not_sell = 0 + dp[index+1][0]

                    profit = max(sell,not_sell)

                dp[index][buy] = profit

        return dp[0][1]                 





            
                














