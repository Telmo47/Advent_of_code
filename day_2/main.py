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
char2 = ""

def verify_letter():
    global char
    global size_key
    global char2
    if char2 == 'r':
        for i in range(Key.count(char2)):
            char = Key[i]
            run_string()
    elif char2 == 'v':
        for i in range(Key.count(char2)):
            char = Key[i]
            run_string()
    elif char2 == 'b':
        for i in range(Key.count(char2)):
            char = Key[i]
            run_string()
    elif char2 == 'g':
        for i in range(Key.count(char2)):
            char = Key[i]
            run_string()
    elif char2 == 'y':
        for i in range(Key.count(char2)):
            char = Key[i]
            run_string()
    elif char2 == 'o':
        for i in range(Key.count(char2)):
            char = Key[i]
            run_string()
    else:
        pass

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


def sort_key():
    global size_key
    global Key
    global char2
    while True:
        if 'r' in Key:
            sorted_key = ''.join(sorted(Key, key=lambda letra: letra != 'r'))
            Key = sorted_key
            char2 = 'r'
            verify_letter()
            Key = Key.replace('r', '')
            size_key = len(Key)
        elif 'v' in Key:
            sorted_key = ''.join(sorted(Key, key=lambda letra: letra != 'v'))
            Key = sorted_key
            char2 = 'v'
            verify_letter()
            Key = Key.replace('v', '')
            size_key = len(Key)
        elif 'b' in Key:
            sorted_key = ''.join(sorted(Key, key=lambda letra: letra != 'b'))
            Key = sorted_key
            char2 = 'b'
            verify_letter()
            Key = Key.replace('b', '')
            size_key = len(Key)
        elif 'g' in Key:
            sorted_key = ''.join(sorted(Key, key=lambda letra: letra != 'g'))
            Key = sorted_key
            char2 = 'g'
            verify_letter()
            Key = Key.replace('g', '')
            size_key = len(Key)
        elif 'y' in Key:
            sorted_key = ''.join(sorted(Key, key=lambda letra: letra != 'y'))
            Key = sorted_key
            char2 = 'y'
            verify_letter()
            Key = Key.replace('y', '')
            size_key = len(Key)
        elif 'o' in Key:
            sorted_key = ''.join(sorted(Key, key=lambda letra: letra != 'o'))
            Key = sorted_key
            char2 = 'o'
            verify_letter()
            Key = Key.replace('o', '')
            size_key = len(Key)
        else:
            break


def main():
    sort_key()
    print(count) 

main()