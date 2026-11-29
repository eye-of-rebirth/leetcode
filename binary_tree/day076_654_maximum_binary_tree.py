# 654.最大二叉树 / 二叉树 / medium
# 参考解法，待独立补做。

class Solution:
    def constructMaximumBinaryTree(self, nums):
        stack = []

        for value in nums:
            node = TreeNode(value)
            # 最后弹出的节点是当前节点左子树的根。
            while stack and stack[-1].val < value:
                node.left = stack.pop()

            if stack:
                stack[-1].right = node
            stack.append(node)

        return stack[0] if stack else None
