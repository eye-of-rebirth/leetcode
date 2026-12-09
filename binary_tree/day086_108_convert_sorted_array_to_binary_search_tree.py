# 108.将有序数组转换为二叉搜索树 / 二叉树 / easy
# 参考解法，待独立补做。


class Solution:
    def sortedArrayToBST(self, nums):
        def build(left, right):
            if left > right:
                return None

            middle = (left + right) // 2
            node = TreeNode(nums[middle])
            node.left = build(left, middle - 1)
            node.right = build(middle + 1, right)
            return node

        return build(0, len(nums) - 1)
