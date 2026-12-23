# 136. Single Number (Easy)
# Time Complexity: O(N) - duyệt qua mảng nums đúng 1 lần
# Space Complexity: O(1) - chỉ dùng 1 biến tích lũy XOR

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        res = 0
        for num in nums:
            res ^= num
        return res

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: nums = [2, 2, 1] -> 1
    print(sol.singleNumber([2, 2, 1]))        # Output: 1

    # Test Example 2: nums = [4, 1, 2, 1, 2] -> 4
    print(sol.singleNumber([4, 1, 2, 1, 2]))  # Output: 4

    # Test Example 3: nums = [1] -> 1
    print(sol.singleNumber([1]))              # Output: 1
