# 140. Word Break II (Hard)
# Time Complexity: O(N * 2^N) trong trường hợp xấu nhất về số lượng câu trả về
# Space Complexity: O(N * 2^N) - bộ nhớ lưu memo và danh sách kết quả

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        word_set = set(wordDict)
        if not word_set:
            return []

        n = len(s)
        max_len = max(len(w) for w in word_set)
        memo: dict[int, list[str]] = {}

        def dfs(start: int) -> list[str]:
            if start in memo:
                return memo[start]
            if start == n:
                return [""]

            sentences: list[str] = []
            limit = min(n, start + max_len)
            for end in range(start + 1, limit + 1):
                word = s[start:end]
                if word in word_set:
                    for rest in dfs(end):
                        sentences.append(f"{word} {rest}" if rest else word)

            memo[start] = sentences
            return sentences

        return dfs(0)

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1
    print(sol.wordBreak("catsanddog", ["cat", "cats", "and", "sand", "dog"]))

    # Test Example 2
    print(sol.wordBreak(
        "pineapplepenapple",
        ["apple", "pen", "applepen", "pine", "pineapple"],
    ))

    # Test Example 3
    print(sol.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]))
