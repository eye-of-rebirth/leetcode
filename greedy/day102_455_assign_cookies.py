# 455.分发饼干 / 贪心 / easy
# 参考解法，待独立补做。


class Solution:
    def findContentChildren(self, g, s):
        appetites = sorted(g)
        cookies = sorted(s)
        matched = 0

        for size in cookies:
            if matched == len(appetites):
                break
            # 把当前能满足最小胃口的饼干分给这个孩子。
            if size >= appetites[matched]:
                matched += 1

        return matched
