from typing import Dict # this adds type hinting for Dict
from collections import Counter

def count_characters(word: str) -> Dict[str, int]:
    # count = {}
    # for w in word:
    #     if w in count:
    #         count[w] += 1
    #     else:
    #         count[w] = 1
    # return count

    # return {w: word.count(w) for w in word}

    # count = {}
    # for ch in word:
    #     count[ch] = count.get(ch, 0) + 1
    # return count

    return dict(Counter(word))



# don't modify below this line
print(count_characters("hello"))
print(count_characters("world"))
print(count_characters("hello world"))
print(count_characters("this is a longer sentence"))
