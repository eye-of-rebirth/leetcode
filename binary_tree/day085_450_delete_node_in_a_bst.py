# 450.删除二叉搜索树中的节点 / 二叉树 / medium
# 参考解法，待独立补做。


class Solution:
    def deleteNode(self, root, key):
        parent = None
        node = root
        while node is not None and node.val != key:
            parent = node
            node = node.left if key < node.val else node.right

        if node is None:
            return root

        if node.left is not None and node.right is not None:
            # 用右子树的最小值替换，再删除原来的后继节点。
            successor_parent = node
            successor = node.right
            while successor.left is not None:
                successor_parent = successor
                successor = successor.left
            node.val = successor.val
            parent, node = successor_parent, successor

        replacement = node.left if node.left is not None else node.right
        if parent is None:
            return replacement
        if parent.left is node:
            parent.left = replacement
        else:
            parent.right = replacement

        return root
