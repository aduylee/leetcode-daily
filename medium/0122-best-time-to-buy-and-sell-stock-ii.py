# 122. Best Time to Buy and Sell Stock II (Medium)
# Time Complexity: O(N) - duyệt qua mảng prices đúng 1 lần
# Space Complexity: O(1) - chỉ dùng biến lưu tổng lợi nhuận

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        total_profit = 0

        for i in range(1, len(prices)):
            if prices[i] > prices[i - 1]:
                total_profit += prices[i] - prices[i - 1]

        return total_profit

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: prices = [7, 1, 5, 3, 6, 4] -> 7 ((5 - 1) + (6 - 3) = 4 + 3)
    print(sol.maxProfit([7, 1, 5, 3, 6, 4]))  # Output: 7

    # Test Example 2: prices = [1, 2, 3, 4, 5] -> 4
    print(sol.maxProfit([1, 2, 3, 4, 5]))     # Output: 4

    # Test Example 3: prices = [7, 6, 4, 3, 1] -> 0
    print(sol.maxProfit([7, 6, 4, 3, 1]))     # Output: 0
