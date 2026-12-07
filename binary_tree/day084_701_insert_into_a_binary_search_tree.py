# 701.二叉搜索树中的插入操作 / 二叉树 / medium
# 参考解法，待独立补做。


class Solution:
    def insertIntoBST(self, root, val):
        new_node = TreeNode(val)
        if root is None:
            return new_node

        node = root
        while True:
            if val < node.val:
                if node.left is None:
                    node.left = new_node
                    return root
                node = node.left
            else:
                if node.right is None:
                    node.right = new_node
                    return root
                node = node.right
