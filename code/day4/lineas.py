from b import calculate_common_values_power
file_path = 'code/day4/2.txt' 
lineas = []
with open(file_path, 'r') as file:
    for line in file:
        lineas.append(line.rstrip())

matrix = []
for linea in lineas:
    matrix.append(calculate_common_values_power(linea))


print(matrix)


result_list = [x for x in matrix if x != 0.5]

print("List after deleting 0.5 values:", result_list)
print(sum(result_list))




            
     
        
        
        
        
        
        
    