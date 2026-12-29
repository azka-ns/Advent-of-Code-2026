# Today, I rediscovered the joy of using Python's index finding function 
# i.e., lst.index(element, start, end)
# whereby, it includes the starting point in the search area but searches upto index end-1

# approach: I made a list with two instances of the waypoint pattern 'roygbv' as this enabled me to make my lookup table using the index function
# for each letter in the 6-letter pattern, I found its first instance, which then became the 'start', narrowing the search space
# the distance to each next letter was computed using the difference between its first appearance in my restricted search space, and my current index (first_instance)
# this is implemented in lines 16 to 20

global main_lookup
lst = "roygbvroygbv"
lst = list(lst)
main_lookup = {}
for item in 'roygbv':
    main_lookup[item] = {}
    first_instance = lst.index(item)
    for my_item in 'roygbv':
        item_instance = lst.index(my_item, first_instance+1, len(lst))
        dst = item_instance - first_instance
        main_lookup[item][my_item] = dst

# main_lookup is a nested dictionary containing whereby main_lookup[x][y] yields the distance between starting point x and end point y 
total_dst = 0
first_move = order[0]
total_dst += main_lookup['r'][first_move]
additions = 1
for i in range(len(order)-1):
    additions += 1
    current = order[i]
    next = order[i+1]
    weight = main_lookup[current][next]
    total_dst += weight

# to check that the number of additions performed equal the number of letters in the movement command. They are equal because we also account 
# for the first movement, moving from starting point 'r' to the first letter, i.e., order[0]
print(additions)
print(len(order))
print(total_dst)

# Part 2
# this is admittedly not an efficient solution but it's my 4th challenge of the day so...
# I had to make main_lookup a global item so it could be accessed inside the maximum(starting_p, m_dict) function

# the maximum function returns the key (basically, the element out of 'roygbv' which bears the maximum distance from the starting point 
def maximum(starting_p, m_dict):
    max_dst = 0
    key = None
    for item in m_dict.keys():
        dst = main_lookup[starting_p][item]
        if dst >= max_dst:
            max_dst = dst
            key = item
    return key

collections_dict = {}
for letter in order:
    if letter not in collections_dict:
        collections_dict[letter] = 1
    else:
        collections_dict[letter] += 1

starting_point = 'r'
total_dst = 0
for letter in order:
    max_dst_key = maximum(starting_point, collections_dict)
    max_dst = main_lookup[starting_point][max_dst_key]
    total_dst += max_dst
    # once the code retrieves the most distant letter, its frequency is decremented by 1
    collections_dict[max_dst_key] -= 1
    if collections_dict[max_dst_key] == 0:
        # when all the instances of a particular letter are exhausted, I optionally delete the key from collections_dict for a later check
        del collections_dict[max_dst_key]
    starting_point = max_dst_key

print(total_dst)
print(collections_dict) # check = at the end, collections_dict should be an empty dictionary because all the items should have been used

# in a more efficient solution, one would continue drawing from the same letter once the starting_point has been reset, because the maximum distance
# a letter has, is with itself.
# This would reduce the function calls and thus the loop iterations in maximum(starting_p, m_dict) function.
