class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        left, right = 0, 1
        while right < len(prices):
            #If better sell day in the future
            if prices[right] > prices[left]:
                #Move left pointer to right and move right up 1
                profit = prices[right] - prices[left]
                max_profit = max(max_profit, profit)
            elif prices[right] < prices[left]:
                left = right
            right += 1
        return max_profit


        
        

