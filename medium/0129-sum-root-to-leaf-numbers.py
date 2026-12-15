# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 129. Sum Root to Leaf Numbers (Medium)
# Time Complexity: O(N) - thăm mỗi nút trong cây đúng 1 lần
# Space Complexity: O(H) - độ sâu ngăn xếp đệ quy (O(log N) cây cân bằng, O(N) cây lệch)

class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        def dfs(node: TreeNode | None, curr_num: int) -> int:
            if not node:
                return 0

            curr_num = curr_num * 10 + node.val

            # Nếu là nút lá (không có con trái và con phải)
            if not node.left and not node.right:
                return curr_num

            return dfs(node.left, curr_num) + dfs(node.right, curr_num)

        return dfs(root, 0)

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: root = [1, 2, 3] -> 12 + 13 = 25
    root1 = TreeNode(1, TreeNode(2), TreeNode(3))
    print(sol.sumNumbers(root1))  # Output: 25

    # Test Example 2: root = [4, 9, 0, 5, 1] -> 495 + 491 + 40 = 1026
    root2 = TreeNode(4,
                     TreeNode(9, TreeNode(5), TreeNode(1)),
                     TreeNode(0))
    print(sol.sumNumbers(root2))  # Output: 1026
