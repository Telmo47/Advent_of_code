#part 1

a = []
hashmap = {}
j = 0
h = 0
mul = 1
mul2 = 1

with open('input.txt', 'r') as file:
    # Read and append each line to the list
    for line in file:
        line = line.replace('\n', '')
        a.append(line)
        




for i in range(len(a)):
    if a[i] in hashmap:
        hashmap[a[i]] += 1
   
        #print (a[i])
    else:
        hashmap[a[i]] = 1
        #print (a[i])
while j < 3:
    chave = max(hashmap, key=hashmap.get)
    print(chave)         
    print(hashmap[chave])
    mul *= int(chave)
    del hashmap[chave]
    j += 1

# print (mul)


# part 2

while h < 3:
    chave = min(hashmap, key=hashmap.get)
    print(chave)         
    print(hashmap[chave])
    mul2 *= int(chave)
    del hashmap[chave]
    h += 1

print (mul2)
    