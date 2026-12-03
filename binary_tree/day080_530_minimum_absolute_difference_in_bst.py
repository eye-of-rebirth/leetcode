# 530.二叉搜索树的最小绝对差 / 二叉树 / easy
# 参考解法，待独立补做。

class Solution:
    def getMinimumDifference(self, root):
        stack = []
        node = root
        previous = None
        minimum = None

        while node is not None or stack:
            while node is not None:
                stack.append(node)
                node = node.left

            node = stack.pop()
            if previous is not None:
                # 中序遍历按升序访问，最小差值一定来自相邻节点。
                difference = node.val - previous
                if minimum is None or difference < minimum:
                    minimum = difference

            previous = node.val
            node = node.right

        return minimum
