from lineas import matrix
# Example 2x3 list
'''
my_list = [
    ["4","6","7",".",".","1","1","4",".","."],
    [".",".",".","*",".",".",".",".",".","."],
    [".",".","3","5",".",".","6","3","3","."]
]
'''
my_list = matrix

def is_special_char_present(string):
    for char in string:
        if not (char.isalnum() or char.isspace() or char == '.' or char.isdigit()):
            return True  # Special character found
    
    return False  # No special character found

# Assuming both rows have the same length
num_rows = len(my_list)
num_cols = len(my_list[0])

# Function to compare diagonals
def compare_diagonals(row, col, direction):
    try:
        if direction == 'right':
            if my_list[row][col].isdigit()  and  is_special_char_present(my_list[row + 1][col + 1]):
                return [row,col]
            elif is_special_char_present(my_list[row][col]) and my_list[row + 1][col + 1].isdigit():
                return [row + 1,col + 1]

        elif direction == 'left':
            if my_list[row][col].isdigit() and is_special_char_present(my_list[row + 1][col - 1]):
                return [row,col]
            elif is_special_char_present(my_list[row][col]) and my_list[row + 1][col - 1].isdigit():
                return [row + 1,col -1]

        elif direction == 'down':
            if my_list[row][col].isdigit() and is_special_char_present(my_list[row + 1][col]):
                return [row,col]
            elif is_special_char_present(my_list[row][col]) and my_list[row + 1][col].isdigit():
                return [row + 1,col]

        elif direction == 'next':
            if my_list[row][col].isdigit() and is_special_char_present(my_list[row][col + 1]):
                return [row,col]
            elif is_special_char_present(my_list[row][col]) and my_list[row][col + 1].isdigit():
                return [row,col + 1]
    except IndexError:
        pass

# List to store comparison results
diagonal_comparisons = []

# Comparing each diagonal
for row in range(num_rows):
    for col in range(num_cols):
        if col < num_cols - 1:
            diagonal_comparisons.append(compare_diagonals(row, col, 'right'))

        if col > 0:
            diagonal_comparisons.append(compare_diagonals(row, col, 'left'))

        if row < num_rows - 1:
            diagonal_comparisons.append(compare_diagonals(row, col, 'down'))

        if col < col - 1:
            diagonal_comparisons.append(compare_diagonals(row, col, 'next'))

#print(diagonal_comparisons)
# Remove None elements before sorting
filtered_diagonal_comparisons = [elem for elem in diagonal_comparisons if elem is not None]

# Sort the filtered list of lists in ascending order by elements
sorted_diagonal_comparisons = sorted(filtered_diagonal_comparisons, key=lambda x: (x[0], x[1]))

# Display the sorted list of lists
print("Sorted list of lists in ascending order:")
for sublist in sorted_diagonal_comparisons:
    print(sublist)

print(len(sorted_diagonal_comparisons))
#print(sorted_diagonal_comparisons)

grouped_values = {}
for x in sorted_diagonal_comparisons:
    if x[0] in grouped_values:
        grouped_values[x[0]].append(x)
    else:
        grouped_values[x[0]] = [x]

# Convert grouped values to a list
result = list(grouped_values.values())

print(result[-1])



#data = [[139, 35], [139, 56], [139, 85], [139, 92], [139, 93], [139, 94], [139, 97], [139, 98]]

for row in result:
    i = 0
    while i < len(row) - 1:
        if row[i][1] + 1 == row[i + 1][1]:
            del row[i]
        else:
            i += 1
    #print(row)

print(result[-1])
print(len(result))
