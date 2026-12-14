from typing import List


def reverse_list(arr: List[int]) -> List[int]:
    # arr.reverse()
    # return arr
    resultArr = []
    arr.reverse()
    for num in arr:
        resultArr.append(num)
    return resultArr


# do not modify below this line
print(reverse_list([1, 2, 3]))
print(reverse_list([3, 2, 1, 4, 6, 2]))
print(reverse_list([1, 9, 7, 3, 2, 1, 4, 6, 2]))
