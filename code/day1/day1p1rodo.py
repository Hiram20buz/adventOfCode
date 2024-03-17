file_path = 'code/day1/2.txt' 
sumas = []
with open(file_path, 'r') as file:
    for line in file:
        digits = ''.join(filter(str.isdigit, line))
        print("Digits:", digits)
        x = list(digits)
        if (len(x) == 1):
            sumas.append(int(digits*2))
        if (len(x) > 1):
            sumas.append(int(x[0] + x[-1]))
            
print(sumas)
print("The total is: ", sum(sumas))
