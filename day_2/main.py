with open('input.txt', 'r') as file:
    # Read and append each line to the list
    Key = ''
    line = file.readline()
    Key += line.strip()
    
    while line:
        line = file.readline()

j = 0
size_key = len(Key)
Big = "roygbv" * (6 * size_key)
count = 0
char = ""

def verify_letter():
    global char
    for i in range(size_key):
        char = Key[i]
        run_string()

def run_string():
    global count
    global char
    global j
    for j in range(j + 1, len(Big)):
        if Big[j] != char:
            count += 1
        else:
            count += 1
            break


def main():
    verify_letter()
    print(count) 

main()