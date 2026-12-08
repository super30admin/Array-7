class WordDistance:

    def __init__(self, wordsDict: List[str]):
        self.locations = {}

        # Store every word with all the positions where it appears
        for i, word in enumerate(wordsDict):
            if word not in self.locations:
                self.locations[word] = []

            self.locations[word].append(i)

    def shortest(self, word1: str, word2: str) -> int:
        list1 = self.locations[word1]
        list2 = self.locations[word2]

        i = 0
        j = 0
        min_distance = float('inf')

        # Compare the positions from both lists
        while i < len(list1) and j < len(list2):
            min_distance = min(min_distance, abs(list1[i] - list2[j]))

            # Move the pointer with the smaller position forward
            if list1[i] < list2[j]:
                i += 1
            else:
                j += 1

        return min_distance


# Explanation:
# I first build a dictionary that stores each word and all its indexes.
# This way, I don't need to search the original list every time shortest() is called.
# Inside shortest(), I take the position lists of the two requested words.
# I use two pointers to compare their positions and keep track of the smallest distance.
# I move the pointer with the smaller index because that is the only way to possibly find a closer pair.

# Time Complexity: O(n) to build the dictionary; O(a + b) per shortest() call.
# Space Complexity: O(n) - The dictionary stores all word positions.