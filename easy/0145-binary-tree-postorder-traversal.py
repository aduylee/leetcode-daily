# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode | None" = None, right: "TreeNode | None" = None):
        self.val = val
        self.left = left
        self.right = right

# 145. Binary Tree Postorder Traversal (Easy)
# Time Complexity: O(N) - mỗi nút được đẩy và lấy khỏi stack đúng 1 lần
# Space Complexity: O(N) - stack và mảng kết quả lưu tối đa N nút

class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        res: list[int] = []
        stack: list[TreeNode] = [root]

        while stack:
            node = stack.pop()
            res.append(node.val)
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)

        res.reverse()
        return res

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: root = [1, null, 2, 3] -> [3, 2, 1]
    root1 = TreeNode(1, None, TreeNode(2, TreeNode(3), None))
    print(sol.postorderTraversal(root1))  # [3, 2, 1]

    # Test cây rỗng -> []
    print(sol.postorderTraversal(None))  # []
