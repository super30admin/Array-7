class Solution:
    def shortestWordDistance(self, wordsDict: List[str], word1: str, word2: str) -> int:
        index1 = -1
        index2 = -1
        min_distance = float('inf')

        for i, word in enumerate(wordsDict):
            if word == word1:
                # When both words are the same, use the previous occurrence
                if word1 == word2:
                    index2 = index1
                index1 = i

            elif word == word2:
                index2 = i

            # Update the answer whenever both positions are available
            if index1 != -1 and index2 != -1:
                min_distance = min(min_distance, abs(index1 - index2))

        return min_distance


# Explanation:
# This problem is almost the same as the first one, but both words can be identical.
# I keep track of the latest positions of the two words while moving through the list.
# If the words are different, I update each position just like in the first problem.
# If both words are the same, I save the previous occurrence before updating the latest index.
# This makes sure I compare two different occurrences instead of calculating a distance of zero.

# Time Complexity: O(n) - I go through the list once.
# Space Complexity: O(1) - I only use a few variables to store indexes and the answer.