from typing import List


def reverse_list(arr: List[int]) -> List[int]:
    # Option 1:
    # arr.reverse()
    # return arr
 
    # Option 2:
    # resultArr = []
    # arr.reverse()
    # for num in arr:
    #     resultArr.append(num)
    # return resultArr

    # Option 3:
    # resultArr = []
    # for i in range(len(arr)-1, -1, -1):
    #     resultArr.append(arr[i])
    # return resultArr

    # Option 4 (intended ig):
    resultArr = []
    while len(arr) > 0:
        resultArr.append(arr.pop())
    return resultArr


# do not modify below this line
print(reverse_list([1, 2, 3]))
print(reverse_list([3, 2, 1, 4, 6, 2]))
print(reverse_list([1, 9, 7, 3, 2, 1, 4, 6, 2]))
