# Input handling
# The puzzle input consists of 3-digit numbers separated by newline characters
# I store the input as one large string. Then, I convert it into a list of characters, and extract
# each 3-digit number by skipping the newline separator between consecutive numbers

# Part 1

input = list(input)
iterator = 0
num_array = []
while iterator < len(input):
    my_num = input[iterator:iterator+3]
    str = ""
    for item in my_num:
        str += item
    num_array.append(int(str))
    iterator += 4

count_list = {}
for element in num_array:
    if element not in count_list:
        count_list[element] = 1
    else:
        count_list[element] += 1

# borrowed from my own solution of 'Top K Frequent Elements' on LeetCode because # brain fog
answer_list = []
for i in range(3):
    greatest = -float("infinity")
    item = ''
    for key, value in count_list.items():
        if key not in answer_list and value >= greatest:
            greatest = value
            item = key
    answer_list.append(item)

# the following block of code checks that the print statement runs only three times, and only for keys that are a part of count_list dictionary
for key, value in count_list.items():
    if value >= 6:
        print(key, value)

# computing the final product
result = math.prod(answer_list)
print(result)

# Part 2
# For part 2, I just changed the comparison metrics around from part 1 to find the three least frequent elements

answer_list = []
for i in range(3):
    greatest = float("infinity")
    item = ''
    for key, value in count_list.items():
        if key not in answer_list and value <= greatest:
            greatest = value
            item = key
    answer_list.append(item)

# Manually finding the number of appearances of the three least frequent elements
print(answer_list)
print(count_list[114])
print(count_list[772])
print(count_list[785])

# the block of code below prints all (key, value) pairs where value <= 2 (because 2 is the highest frequency in the answer_list computed above
# It helps me manually confirm that there are only three elements with appearances less or equal to 2 
# And that they are the same as those in my answer_list array

for key, value in count_list.items():
    if value <= 2:
        print(key, value)

result = math.prod(answer_list)
print(result)
