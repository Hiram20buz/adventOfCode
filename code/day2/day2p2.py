def getLista(enunciado):
    lst = []
    game_rounds = enunciado.split(';')
    
    game_list = [round.strip().split(':') for round in game_rounds]
    
    split_game = [[subitem.strip().split(', ') for subitem in round] for round in game_list]
    
    for val1 in split_game:
        for val2 in val1:
            for val3 in val2:
                lst.append(val3)
                
    return lst


def countColor(lista,buscar):
    valoresColor = []
    for color in lista:
        if buscar in color:
            valoresColor.append(int(''.join(filter(str.isdigit, color))))
            
    return valoresColor
    

def agregar(lst):
    return max(countColor(lst,"red"))*max(countColor(lst,"green"))*max(countColor(lst,"blue"))
        
#print(agregar())
file_path = 'code/day2/rodo.txt' 
sumas = []
with open(file_path, 'r') as file:
    for line in file:
        lst = getLista(line)
        print(lst)
        sumas.append(agregar(lst))
            
print(sumas)
while -1 in sumas:
    sumas.remove(-1)
print("The total is: ", sum(sumas))

print(sumas)
