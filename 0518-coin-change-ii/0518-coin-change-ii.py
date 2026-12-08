class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        n = len(coins)
        dp = [[-1 for i in range(amount+1)] for i in range(n+1)]
        def f(index,rem):
            if index == n:
                if rem == 0:
                    return 1
                else:
                    return 0
            if dp[index][rem] != -1:
                return dp[index][rem]            
            not_take = f(index+1,rem)
            take = 0
            if rem >= coins[index]:
                take = f(index,rem-coins[index])
            dp[index][rem] = take+not_take
            return dp[index][rem]   
        return f(0,amount)     