file_path = 'code/day3/p1/1.txt' 
lineas = []
with open(file_path, 'r') as file:
    for line in file:
        lineas.append(line.rstrip())

matrix = []
for linea in lineas:
    matrix.append(list(linea))

print(matrix)

            
     
        
        
        
        
        
        
    