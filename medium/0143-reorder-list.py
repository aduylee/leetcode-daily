# Definition for singly-linked list.
class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None):
        self.val = val
        self.next = next

# 143. Reorder List (Medium)
# Time Complexity: O(N) - tìm giữa, đảo nửa sau và trộn đều tuyến tính
# Space Complexity: O(1) - thao tác con trỏ in-place

class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head or not head.next:
            return

        # 1. Tìm điểm giữa bằng slow/fast
        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        # 2. Đảo ngược nửa sau
        prev = None
        curr = slow.next
        slow.next = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # 3. Trộn xen kẽ hai nửa
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    def to_list(values: list[int]) -> ListNode | None:
        dummy = ListNode(0)
        curr = dummy
        for v in values:
            curr.next = ListNode(v)
            curr = curr.next
        return dummy.next

    def to_array(head: ListNode | None) -> list[int]:
        out = []
        while head:
            out.append(head.val)
            head = head.next
        return out

    sol = Solution()

    # Test Example 1: [1, 2, 3, 4] -> [1, 4, 2, 3]
    h1 = to_list([1, 2, 3, 4])
    sol.reorderList(h1)
    print(to_array(h1))  # [1, 4, 2, 3]

    # Test Example 2: [1, 2, 3, 4, 5] -> [1, 5, 2, 4, 3]
    h2 = to_list([1, 2, 3, 4, 5])
    sol.reorderList(h2)
    print(to_array(h2))  # [1, 5, 2, 4, 3]
