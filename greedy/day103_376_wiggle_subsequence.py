# 376.摆动序列 / 贪心 / medium
# 参考解法，待独立补做。


class Solution:
    def wiggleMaxLength(self, nums):
        length = 1
        previous_direction = 0

        for index in range(1, len(nums)):
            difference = nums[index] - nums[index - 1]
            if difference == 0:
                continue

            direction = 1 if difference > 0 else -1
            # 同方向的一段只计一次，平坡不改变上一次的方向。
            if direction != previous_direction:
                length += 1
                previous_direction = direction

        return length
