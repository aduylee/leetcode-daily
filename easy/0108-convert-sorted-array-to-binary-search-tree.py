# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 108. Convert Sorted Array to Binary Search Tree (Easy)
# Time Complexity: O(N) - mỗi phần tử trong mảng được duyệt đúng 1 lần để tạo nút
# Space Complexity: O(log N) - độ sâu tối đa của ngăn xếp đệ quy trên cây cân bằng

class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def helper(left: int, right: int) -> TreeNode | None:
            if left > right:
                return None

            mid = (left + right) // 2
            root = TreeNode(nums[mid])

            root.left = helper(left, mid - 1)
            root.right = helper(mid + 1, right)

            return root

        return helper(0, len(nums) - 1)

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    from collections import deque
    def level_order(root):
        if not root: return []
        res, q = [], deque([root])
        while q:
            node = q.popleft()
            if node:
                res.append(node.val)
                q.append(node.left)
                q.append(node.right)
            else:
                res.append(None)
        while res and res[-1] is None:
            res.pop()
        return res

    sol = Solution()
    
    # Test Example 1: nums = [-10, -3, 0, 5, 9]
    tree1 = sol.sortedArrayToBST([-10, -3, 0, 5, 9])
    print(level_order(tree1))  # Output: [0, -10, 5, None, -3, None, 9]

    # Test Example 2: nums = [1, 3]
    tree2 = sol.sortedArrayToBST([1, 3])
    print(level_order(tree2))  # Output: [1, None, 3]