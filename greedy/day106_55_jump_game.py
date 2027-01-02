# 55.跳跃游戏 / 贪心 / medium
# 参考解法，待独立补做。


class Solution:
    def canJump(self, nums):
        farthest = 0
        last_index = len(nums) - 1

        for index, max_jump in enumerate(nums):
            if index > farthest:
                return False

            # 只有当前位置可达时，才能用它扩展覆盖范围。
            farthest = max(farthest, index + max_jump)
            if farthest >= last_index:
                return True

        return False
