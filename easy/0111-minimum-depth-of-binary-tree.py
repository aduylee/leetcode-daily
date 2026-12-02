from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 111. Minimum Depth of Binary Tree (Easy)
# Time Complexity: O(N) - trong trường hợp xấu nhất duyệt qua N nút (thực tế dừng ngay ở nút lá nông nhất)
# Space Complexity: O(N) - kích thước tối đa của hàng đợi BFS

class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        queue = deque([(root, 1)])

        while queue:
            node, depth = queue.popleft()

            # Gặp nút lá đầu tiên -> đây chính là đường đi ngắn nhất
            if not node.left and not node.right:
                return depth

            if node.left:
                queue.append((node.left, depth + 1))
            if node.right:
                queue.append((node.right, depth + 1))

        return 0

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: root = [3, 9, 20, null, null, 15, 7] -> 2
    root1 = TreeNode(3,
                     TreeNode(9),
                     TreeNode(20, TreeNode(15), TreeNode(7)))
    print(sol.minDepth(root1))  # Output: 2

    # Test Example 2: root = [2, null, 3, null, 4, null, 5, null, 6] -> 5
    root2 = TreeNode(2, None,
                     TreeNode(3, None,
                              TreeNode(4, None,
                                       TreeNode(5, None, TreeNode(6)))))
    print(sol.minDepth(root2))  # Output: 5