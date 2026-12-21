# 134. Gas Station (Medium)
# Time Complexity: O(N) - duyệt qua mảng gas và cost đúng 1 lần
# Space Complexity: O(1) - chỉ dùng vài biến tổng và con trỏ start

class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        total_tank = 0
        curr_tank = 0
        start = 0

        for i in range(len(gas)):
            diff = gas[i] - cost[i]
            total_tank += diff
            curr_tank += diff

            if curr_tank < 0:
                start = i + 1
                curr_tank = 0

        return start if total_tank >= 0 else -1

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: gas = [1,2,3,4,5], cost = [3,4,5,1,2] -> 3
    print(sol.canCompleteCircuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]))  # Output: 3

    # Test Example 2: gas = [2,3,4], cost = [3,4,3] -> -1
    print(sol.canCompleteCircuit([2, 3, 4], [3, 4, 3]))  # Output: -1
