from collections import deque

class Solution(object):
    def ladderLength(self, beginWord, endWord, wordList):

        word_set = set(wordList)

        if endWord not in word_set:
            return 0

        queue = deque([(beginWord, 1)])

        while queue:

            word, steps = queue.popleft()

            if word == endWord:
                return steps

            for i in range(len(word)):

                for char in "abcdefghijklmnopqrstuvwxyz":

                    new_word = word[:i] + char + word[i+1:]

                    if new_word in word_set:

                        word_set.remove(new_word)

                        queue.append((new_word, steps + 1))

        return 0

        


