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

#lst1 = getLista(game_string)
#print(lst1)

def countColor(lista,buscar):
    valoresColor = []
    for color in lista:
        if buscar in color:
            valoresColor.append(int(''.join(filter(str.isdigit, color))))
            
    return valoresColor
    
#print(countColor(lst1,"Game"))
#print(countColor(lst1,"red"))
#print(countColor(lst1,"green"))
#print(countColor(lst1,"blue"))

totalRed = 12
totalGreen = 13
totalBlue = 14 

def agregar(lst1):
    for bola in countColor(lst1,"red"):
        if bola > totalRed:
            return -1
            
    for bola in countColor(lst1,"green"):
        if bola > totalGreen:
            return -1
        
    for bola in countColor(lst1,"blue"):
        if bola > totalBlue:
            return -1
    else:
        return int(countColor(lst1,"Game")[0])
        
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
