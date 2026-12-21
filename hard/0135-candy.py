# 135. Candy (Hard)
# Time Complexity: O(N) - duyệt mảng hai lần
# Space Complexity: O(N) - mảng candies lưu số kẹo của từng trẻ

class Solution:
    def candy(self, ratings: list[int]) -> int:
        n = len(ratings)
        candies = [1] * n

        # Đảm bảo điều kiện so với hàng xóm bên trái
        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                candies[i] = candies[i - 1] + 1

        # Đảm bảo điều kiện so với hàng xóm bên phải (giữ max để không phá lượt trái)
        for i in range(n - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candies[i] = max(candies[i], candies[i + 1] + 1)

        return sum(candies)

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: ratings = [1, 0, 2] -> 5 ([2, 1, 2])
    print(sol.candy([1, 0, 2]))  # Output: 5

    # Test Example 2: ratings = [1, 2, 2] -> 4 ([1, 2, 1])
    print(sol.candy([1, 2, 2]))  # Output: 4
