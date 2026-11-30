# 617.合并二叉树 / 二叉树 / easy
# 参考解法，待独立补做。

class Solution:
    def mergeTrees(self, root1, root2):
        if root1 is None:
            return root2
        if root2 is None:
            return root1

        # 在第一棵树上合并，栈只存两边都存在的节点对。
        stack = [(root1, root2)]
        while stack:
            first, second = stack.pop()
            first.val += second.val

            if first.left is None:
                first.left = second.left
            elif second.left is not None:
                stack.append((first.left, second.left))

            if first.right is None:
                first.right = second.right
            elif second.right is not None:
                stack.append((first.right, second.right))

        return root1
