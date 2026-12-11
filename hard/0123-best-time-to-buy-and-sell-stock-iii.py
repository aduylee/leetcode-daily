# 123. Best Time to Buy and Sell Stock III (Hard)
# Time Complexity: O(N) - duyệt qua mảng prices đúng 1 lần
# Space Complexity: O(1) - chỉ dùng 4 biến trạng thái hằng số

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy1 = buy2 = float("-inf")
        sell1 = sell2 = 0

        for price in prices:
            sell2 = max(sell2, buy2 + price)
            buy2 = max(buy2, sell1 - price)
            sell1 = max(sell1, buy1 + price)
            buy1 = max(buy1, -price)

        return sell2

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: prices = [3,3,5,0,0,3,1,4] -> 6 ((3 - 0) + (4 - 1) = 3 + 3)
    print(sol.maxProfit([3, 3, 5, 0, 0, 3, 1, 4]))  # Output: 6

    # Test Example 2: prices = [1,2,3,4,5] -> 4 (1 giao dịch: 5 - 1 = 4)
    print(sol.maxProfit([1, 2, 3, 4, 5]))           # Output: 4

    # Test Example 3: prices = [7,6,4,3,1] -> 0
    print(sol.maxProfit([7, 6, 4, 3, 1]))           # Output: 0
