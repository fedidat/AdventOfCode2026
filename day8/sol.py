FILENAME = "day8/input.txt"
#FILENAME = "day8/example.txt"

f = open(FILENAME, "r", encoding="utf-8").read().splitlines()
[seed, start, length] = [l.split(': ')[1] for l in f]
start, length = int(start), int(length)

def letter_at(index):
    while index > len(seed):
        after_seed = index - len(seed)
        group = round((2 * after_seed) ** 0.5)
        group_end = group * (group + 1) // 2
        offset_from_end = group_end - after_seed
        index = group + offset_from_end
    return seed[index - 1]

def password_for_offset(offset):
    password = ''
    for i in range(length):
        password += letter_at(start + offset + i)
    print(password)

password_for_offset(0)
password_for_offset(100000000000000)

