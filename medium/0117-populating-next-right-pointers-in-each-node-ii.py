from typing import Optional

# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next

# 117. Populating Next Right Pointers in Each Node II (Medium)
# Time Complexity: O(N) - mỗi nút trong cây được thăm đúng 1 lần
# Space Complexity: O(1) - chỉ sử dụng nút giả dummy và các con trỏ hằng số

class Solution:
    def connect(self, root: 'Node') -> 'Node':
        curr = root

        while curr:
            dummy = Node(0)
            tail = dummy

            # Duyệt ngang tầng hiện tại và nối các nút con ở tầng dưới vào tail
            while curr:
                if curr.left:
                    tail.next = curr.left
                    tail = tail.next
                if curr.right:
                    tail.next = curr.right
                    tail = tail.next
                curr = curr.next

            # Chuyển xuống nút đầu tiên của tầng vừa nối xong
            curr = dummy.next

        return root

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    from collections import deque

    def serialize_with_next(root):
        if not root:
            return []
        res = []
        # Tìm nút đầu tiên của mỗi tầng bằng BFS để kiểm tra con trỏ next
        q = deque([root])
        while q:
            level_start = q[0]
            curr = level_start
            while curr:
                res.append(curr.val)
                curr = curr.next
            res.append('#')

            for _ in range(len(q)):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return res

    sol = Solution()

    # Test Example 1: root = [1, 2, 3, 4, 5, null, 7]
    root1 = Node(1,
                 Node(2, Node(4), Node(5)),
                 Node(3, None, Node(7)))
    sol.connect(root1)
    print(serialize_with_next(root1))  # Output: [1, '#', 2, 3, '#', 4, 5, 7, '#']

    # Test Example 2: root = []
    print(serialize_with_next(sol.connect(None)))  # Output: []