from typing import List


def get_index_of_seven(nums: List[int]) -> int:
    try:
        return nums.index(7)
    except ValueError:
        return -1



def get_dist_between_sevens(nums: List[int]) -> int:
    # index1, index2, cnt = 0, 0, 0
    # for i, n in enumerate(nums):
    #     if n == 7:
    #         if cnt == 0:
    #             index1 = i
    #             cnt += 1
    #         elif cnt == 1:
    #             index2 = i
    #             break
    # return index2 - index1
    first_seven = -1
    for i, n in enumerate(nums):
        if n == 7:
            if first_seven == -1:
                first_seven = i
            else:
                return i - first_seven
    raise ValueError("There were no at least two occurences of the number 7")



# do not modify below this line
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 8, 9]))
print(get_index_of_seven([2, 4, 7, 5, 7, 8, 4, 2]))

print(get_dist_between_sevens([1, 2, 7, 4, 5, 6, 7, 8, 9]))
print(get_dist_between_sevens([2, 7, 7, 7, 8]))
print(get_dist_between_sevens([7, 4, 8, 4, 2, 7]))
