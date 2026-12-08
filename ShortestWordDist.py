class Solution:
    def shortestDistance(self, wordsDict: List[str], word1: str, word2: str) -> int:
        index1 = -1
        index2 = -1
        min_distance = float('inf')

        for i, word in enumerate(wordsDict):
            if word == word1:
                index1 = i

            if word == word2:
                index2 = i

            # Calculate distance whenever we have found both words
            if index1 != -1 and index2 != -1:
                min_distance = min(min_distance, abs(index1 - index2))

        return min_distance


# Explanation:
# I go through the list only once and keep track of both word positions.
# Whenever I find word1, I update its latest index.
# Whenever I find word2, I update its latest index as well.
# Once I have both positions, I calculate the distance between them.
# I keep the smallest distance found and return it at the end.

# Time Complexity: O(n) - I check every word in the list once.
# Space Complexity: O(1) - I only store two indexes and the minimum distance.