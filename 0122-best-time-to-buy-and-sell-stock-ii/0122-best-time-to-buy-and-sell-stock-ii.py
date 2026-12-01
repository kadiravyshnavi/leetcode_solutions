class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        min_price=prices[0]
        profit=0
        for i in range(len(prices)):
            cost=prices[i]-min_price
            if cost>0:
                profit+=cost
                min_price=prices[i]
            else:
                min_price=min(min_price,prices[i])
        return profit