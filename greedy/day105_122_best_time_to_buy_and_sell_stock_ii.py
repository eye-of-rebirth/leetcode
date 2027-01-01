# 122.买卖股票的最佳时机 II / 贪心 / medium
# 参考解法，待独立补做。


class Solution:
    def maxProfit(self, prices):
        profit = 0
        for day in range(1, len(prices)):
            gain = prices[day] - prices[day - 1]
            # 连续上涨的总收益等于各天涨幅之和。
            if gain > 0:
                profit += gain
        return profit
