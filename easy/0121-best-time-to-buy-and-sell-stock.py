# 121. Best Time to Buy and Sell Stock (Easy)
# Time Complexity: O(N) - duyệt qua mảng prices đúng 1 lần
# Space Complexity: O(1) - chỉ dùng hai biến lưu giá thấp nhất và lợi nhuận lớn nhất

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float("inf")
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price
            else:
                profit = price - min_price
                if profit > max_profit:
                    max_profit = profit

        return max_profit

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: prices = [7, 1, 5, 3, 6, 4] -> 5 (mua 1, bán 6)
    print(sol.maxProfit([7, 1, 5, 3, 6, 4]))  # Output: 5

    # Test Example 2: prices = [7, 6, 4, 3, 1] -> 0
    print(sol.maxProfit([7, 6, 4, 3, 1]))     # Output: 0
