# 98.验证二叉搜索树 / 二叉树 / medium
# 参考解法，待独立补做。

class Solution:
    def isValidBST(self, root):
        stack = []
        node = root
        previous = None

        while node is not None or stack:
            while node is not None:
                stack.append(node)
                node = node.left

            node = stack.pop()
            if previous is not None and node.val <= previous:
                return False
            previous = node.val
            node = node.right

        return True
