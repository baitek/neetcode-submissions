from typing import List

def count_unique_words(words: List[str]) -> int:
    # return len(set(words))
    wordCount = {}
    count = 0
    for word in words:
        if word in wordCount:
            wordCount[word] += 1
        wordCount[word] = 1
    for w, c in wordCount.items():
        if c == 1:
            count += 1
    return count

# do not modify code below this line
print(count_unique_words(["hello", "world", "hello", "goodbye"]))
print(count_unique_words(["hello", "world", "i", "am", "world"]))
print(count_unique_words(["hello", "hello", "hello"]))
print(count_unique_words([]))
