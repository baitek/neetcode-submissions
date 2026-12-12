def add_two_numbers() -> int:
    stdin = input()
    str_list = stdin.split(",")
    num_list = [int(n) for n in str_list]
    return sum(num_list)



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
