from collections import defaultdict

# 126. Word Ladder II (Hard)
# Time Complexity: O(N * L * 26 + Ans * L) - với N là số từ trong wordList, L là độ dài từ, Ans là số đường ngắn nhất
# Space Complexity: O(N * L) - lưu bảng quan hệ cha-con và các từ theo tầng

class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:
        word_set = set(wordList)
        if endWord not in word_set:
            return []

        parents: dict[str, list[str]] = defaultdict(list)
        current_level = {beginWord}
        found = False

        while current_level and not found:
            next_level = set()
            for word in current_level:
                for i in range(len(word)):
                    prefix, suffix = word[:i], word[i + 1:]
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        if ch == word[i]:
                            continue
                        nxt = prefix + ch + suffix
                        if nxt in word_set:
                            if nxt == endWord:
                                found = True
                            next_level.add(nxt)
                            parents[nxt].append(word)

            # Loại bỏ các từ đã thăm ở tầng này sau khi đã ghi nhận đủ mọi cha cùng tầng
            word_set -= next_level
            current_level = next_level

        if not found:
            return []

        res: list[list[str]] = []
        path: list[str] = [endWord]

        def backtrack(word: str) -> None:
            if word == beginWord:
                res.append(path[::-1])
                return
            for p in parents[word]:
                path.append(p)
                backtrack(p)
                path.pop()

        backtrack(endWord)
        return res

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1
    words1 = ["hot", "dot", "dog", "lot", "log", "cog"]
    print(sol.findLadders("hit", "cog", words1))
    # Output: [['hit', 'hot', 'dot', 'dog', 'cog'], ['hit', 'hot', 'lot', 'log', 'cog']]

    # Test Example 2: "cog" không có trong wordList -> []
    words2 = ["hot", "dot", "dog", "lot", "log"]
    print(sol.findLadders("hit", "cog", words2))  # Output: []
