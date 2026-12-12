from typing import List

def read_integers() -> List[int]:
    numbers_list = input().split(",")
    for i in range(len(numbers_list)):
        numbers_list[i] = int(numbers_list[i])
    return numbers_list

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
