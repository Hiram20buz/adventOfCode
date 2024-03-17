input = open('code/day4/1.txt').read()

cards = [l.split('|') for l in input.splitlines()]
winning = [c[0].split()[2:] for c in cards]
have = [c[1].split() for c in cards]
copies = [1 for _ in cards]

#print(cards)
#print(winning)
#print(have)
#print(copies)

#print(len(cards))
for i in range(len(cards)):
    both = {int(c) for c in winning[i]} & {int(c) for c in have[i]}
    #print(both)
    #print(len(both))
    for j in range(len(both)):
        #print(copies[i])
        copies[i+j+1] += copies[i]

#print(copies)
print(sum(copies))