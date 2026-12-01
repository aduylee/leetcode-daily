# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 110. Balanced Binary Tree (Easy)
# Time Complexity: O(N) - mỗi nút được thăm tối đa 1 lần từ dưới lên
# Space Complexity: O(H) - chiều cao ngăn xếp đệ quy (O(log N) nếu cân bằng, O(N) nếu lệch)

class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def check_height(node: TreeNode | None) -> int:
            if not node:
                return 0

            left_h = check_height(node.left)
            if left_h == -1:
                return -1

            right_h = check_height(node.right)
            if right_h == -1:
                return -1

            if abs(left_h - right_h) > 1:
                return -1

            return 1 + max(left_h, right_h)

        return check_height(root) != -1

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: root = [3, 9, 20, null, null, 15, 7] -> True
    root1 = TreeNode(3,
                     TreeNode(9),
                     TreeNode(20, TreeNode(15), TreeNode(7)))
    print(sol.isBalanced(root1))  # Output: True

    # Test Example 2: root = [1, 2, 2, 3, 3, null, null, 4, 4] -> False
    root2 = TreeNode(1,
                     TreeNode(2, TreeNode(3, TreeNode(4), TreeNode(4)), TreeNode(3)),
                     TreeNode(2))
    print(sol.isBalanced(root2))  # Output: False

    # Test Example 3: root = [] -> True
    print(sol.isBalanced(None))  # Output: True