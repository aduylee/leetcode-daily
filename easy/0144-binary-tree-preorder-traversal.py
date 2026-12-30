# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode | None" = None, right: "TreeNode | None" = None):
        self.val = val
        self.left = left
        self.right = right

# 144. Binary Tree Preorder Traversal (Easy)
# Time Complexity: O(N) - mỗi nút được đẩy và lấy khỏi stack đúng 1 lần
# Space Complexity: O(N) - stack lưu tối đa chiều cao cây (O(N) ở cây lệch)

class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        res: list[int] = []
        stack: list[TreeNode] = [root]

        while stack:
            node = stack.pop()
            res.append(node.val)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)

        return res

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: root = [1, null, 2, 3] -> [1, 2, 3]
    root1 = TreeNode(1, None, TreeNode(2, TreeNode(3), None))
    print(sol.preorderTraversal(root1))  # [1, 2, 3]

    # Test cây rỗng -> []
    print(sol.preorderTraversal(None))  # []
