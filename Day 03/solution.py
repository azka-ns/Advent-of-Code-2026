# Part 1
# mainly, used the functionalities of the .find() function

my_array = []
item = 0
while item < len(grid):
    mini_array = ""
    while grid[item] != "\n":
        mini_array += grid[item]
        item += 1
    my_array.append(mini_array)
    item += 1

def row_scanner(row_string, m_array, element_coordinates):
    element_x = element_coordinates[0] # is the row number
    element_y = element_coordinates[1]
    # element_y shows position within that row
    next_hash = row_string.find("#", element_y+1, len(row_string))
    count = 0
    while next_hash != -1:
        horizontal_distance = next_hash - element_y
        if (element_x + horizontal_distance < len(m_array))  and (element_y + horizontal_distance < len(m_array[0])):
            if m_array[element_x + horizontal_distance][element_y] == '#' and m_array[element_x + horizontal_distance][element_y + horizontal_distance] == '#':
                count += 1
        next_hash = row_string.find("#", next_hash + 1, len(row_string))
    return count

main_count = 0
for row in range(len(my_array)):
    for col in range(len(my_array[row])):
        if my_array[row][col] == "#":
            row_count = row_scanner(my_array[row], my_array, (row, col))
            main_count += row_count

print(main_count)

# Part 2
# this was such a brain exercise!
# below is the rewritten code for the scanning function with added functionality to detect rotated squares
# the idea is that it scans all the rows below the current element's row, but only their columns which are to the right of our current element's column
# and then whenever it finds a hash
# its distance with the original hash is calculated
# horizontal distance = difference in their column values
# vertical distance = difference in their row values
# to find the third hash, condition is that m_array[element_x + horizontal_distance][element_y - vertical_distance] must be a hash
# to find the fourth hash, condition is that m_array[element_x + horizontal_distance + vertical_distance][element_y - vertical_distance + horizontal_distance] must be a hash
# necessitates boundary checks
# revised code for part 2

def scanner(row_string, m_array, element_coordinates):
    element_x = element_coordinates[0] # is the row number
    element_y = element_coordinates[1]
    # element_y shows position within that row
    count = 0
    for i in range(element_x, len(m_array)):
        row_string = m_array[i]
        next_hash = row_string.find("#", element_y+1, len(row_string))
        # at this point, next_hash returns the value of the column index within row_string bearing the next #
        # so to find the coordinates of the next # x_coordinate = i and y_coordinate = next_hash
        while next_hash != -1:
            horizontal_distance = next_hash - element_y
            vertical_distance = i - element_x
            if ((element_x + horizontal_distance < len(m_array))  
                and (element_y - vertical_distance >= 0) 
                and (element_x + horizontal_distance + vertical_distance < len(m_array)) 
                and (element_y - vertical_distance + horizontal_distance >= 0 
                and element_y - vertical_distance + horizontal_distance >= 0 < len(m_array[i]))):
                if m_array[element_x + horizontal_distance][element_y - vertical_distance] == '#' and m_array[element_x + horizontal_distance + vertical_distance][element_y - vertical_distance + horizontal_distance] == '#':
                    count += 1
            next_hash = row_string.find("#", next_hash + 1, len(row_string))


    return count

main_count = 0
for row in range(len(my_array)):
    for col in range(len(my_array[row])):
        if my_array[row][col] == "#":
            row_count = scanner(my_array[row], my_array, (row, col))
            main_count += row_count

print(main_count)

