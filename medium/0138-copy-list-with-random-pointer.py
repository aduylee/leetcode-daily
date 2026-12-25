# Definition for a Node.
class Node:
    def __init__(self, x: int, next: "Node | None" = None, random: "Node | None" = None):
        self.val = int(x)
        self.next = next
        self.random = random

# 138. Copy List with Random Pointer (Medium)
# Time Complexity: O(N) - duyệt danh sách 3 lượt tuyến tính
# Space Complexity: O(1) - không tính bộ nhớ của danh sách copy trả về

class Solution:
    def copyRandomList(self, head: "Node | None") -> "Node | None":
        if not head:
            return None

        # 1. Xen kẽ từng node bản sao ngay sau node gốc
        curr = head
        while curr:
            copy = Node(curr.val, curr.next)
            curr.next = copy
            curr = copy.next

        # 2. Gán con trỏ random cho các node bản sao
        curr = head
        while curr:
            if curr.random:
                curr.next.random = curr.random.next
            curr = curr.next.next

        # 3. Tách danh sách bản sao ra khỏi danh sách gốc
        curr = head
        copy_head = head.next
        while curr:
            copy = curr.next
            curr.next = copy.next
            copy.next = copy.next.next if copy.next else None
            curr = curr.next

        return copy_head

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    n0, n1, n2 = Node(7), Node(13), Node(11)
    n0.next, n1.next = n1, n2
    n1.random = n0
    n2.random = n0

    sol = Solution()
    cloned = sol.copyRandomList(n0)
    print(cloned is not None and cloned is not n0)  # True
    print(cloned.val, cloned.random)                 # 7 None
    print(cloned.next.val, cloned.next.random.val)   # 13 7
