def count_and_indexes(string, substring):
    occurrences = []
    index = -1
    while True:
        index = string.find(substring, index + 1)
        if index == -1:
            break
        occurrences.append(index)
    
    return len(occurrences), occurrences
'''
# Example usage:
input_string = "1sevenseven1seven"
input_substring = "seven"

indexes = count_and_indexes(input_string, input_substring)
print(f"Indexes of occurrences: {indexes}")
'''

def concat(valor):
    x = valor
    number_word_dict = {
        '1': 'one',
        '2': 'two',
        '3': 'three',
        '4': 'four',
        '5': 'five',
        '6': 'six',
        '7': 'seven',
        '8': 'eight',
        '9': 'nine'
    }
    
    #x = "24twoonefive"
    #x = "kbdoneightmchpzkxbrtddnfour7clkgfvq6pbdbppfzfive"
    #x = "dvp5one"
    lst1 = []
    # Iterating through key-value pairs in the dictionary
    for key, value in number_word_dict.items():
        #print(f"Key: {key}, Value: {value}")
        if value in x:
            count, indexes = count_and_indexes(x, value)
            for i in range(count):
                lst1.append([key,indexes[i]])
        if key in x:
            for index1, value1 in enumerate(x):
                if value1 == key:
                    lst1.append([key, index1])
            
    #print(lst1)
    lista_ordenada = sorted(lst1, key=lambda x: x[1]) 
    primeros_valores = ''.join([elemento[0] for elemento in lista_ordenada])
    
    #print("Concatenación de los primeros valores de cada lista:")
    #print(primeros_valores)
    return primeros_valores

#print(concat("24twoonefive"))
file_path = 'code/day1/2.txt' 
sumas = []
with open(file_path, 'r') as file:
    for line in file:
        digits = concat(line)
        print(digits +" "+ line)
        x = list(digits)
        if (len(x) == 1):
            sumas.append(int(digits*2))
        if(len(x) > 1):
            sumas.append(int(x[0] + x[-1]))
            
print(sumas)
print("The total is: ", sum(sumas))
    

