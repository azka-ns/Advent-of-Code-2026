# Today, I rediscovered the joy of using Python's index finding function 
# i.e., lst.index(element, start, end)
# whereby, it includes the starting point in the search area but searches upto index end-1

# approach: I made a list with two instances of the waypoint pattern 'roygbv' as this enabled me to make my lookup table using the index function
# for each letter in the 6-letter pattern, I found its first instance, which then became the 'start', narrowing the search space
# the distance to each next letter was computed using the difference between its first appearance in my restricted search space, and my current index (first_instance)
# this is implemented in lines 15 to 19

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
