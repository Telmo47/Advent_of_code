with open('input.txt', 'r') as file:
    # Read and append each line to the list
    Key = ''
    line = file.readline()
    Key += line.strip()
    
    while line:
        line = file.readline()

def verify_letter(Key, char2, count, j, Big):
    if char2 == 'r':
        for i in range(Key.count(char2)):
            char = Key[i]
            count, j = run_string(count, char, j, Big)
    elif char2 == 'v':
        for i in range(Key.count(char2)):
            char = Key[i]
            count, j = run_string(count, char, j, Big)
    elif char2 == 'b':
        for i in range(Key.count(char2)):
            char = Key[i]
            count, j = run_string(count, char, j, Big)
    elif char2 == 'g':
        for i in range(Key.count(char2)):
            char = Key[i]
            count, j = run_string(count, char, j, Big)
    elif char2 == 'y':
        for i in range(Key.count(char2)):
            char = Key[i]
            count, j = run_string(count, char, j, Big)
    elif char2 == 'o':
        for i in range(Key.count(char2)):
            char = Key[i]
            count, j = run_string(count, char, j, Big)
    else:
        pass
    return count, j

def run_string(count, char, j, Big):
    for j in range(j + 1, len(Big)):
        if Big[j] != char:
            count += 1
        else:
            count += 1
            return count, j


def sort_key(size_key, Key, char2, count, j, Big):
    while True:
        if 'r' in Key:
            sorted_key = ''.join(sorted(Key, key=lambda letra: letra != 'r'))
            Key = sorted_key
            char2 = 'r'
            count, j = verify_letter(Key, char2, count, j, Big)
            Key = Key.replace('r', '')
            size_key = len(Key)
        elif 'v' in Key:
            sorted_key = ''.join(sorted(Key, key=lambda letra: letra != 'v'))
            Key = sorted_key
            char2 = 'v'
            count, j = verify_letter(Key, char2, count, j, Big)
            Key = Key.replace('v', '')
            size_key = len(Key)
        elif 'b' in Key:
            sorted_key = ''.join(sorted(Key, key=lambda letra: letra != 'b'))
            Key = sorted_key
            char2 = 'b'
            count, j = verify_letter(Key, char2, count, j, Big)
            Key = Key.replace('b', '')
            size_key = len(Key)
        elif 'g' in Key:
            sorted_key = ''.join(sorted(Key, key=lambda letra: letra != 'g'))
            Key = sorted_key
            char2 = 'g'
            count, j = verify_letter(Key, char2, count, j, Big)
            Key = Key.replace('g', '')
            size_key = len(Key)
        elif 'y' in Key:
            sorted_key = ''.join(sorted(Key, key=lambda letra: letra != 'y'))
            Key = sorted_key
            char2 = 'y'
            count, j = verify_letter(Key, char2, count, j, Big)
            Key = Key.replace('y', '')
            size_key = len(Key)
        elif 'o' in Key:
            sorted_key = ''.join(sorted(Key, key=lambda letra: letra != 'o'))
            Key = sorted_key
            char2 = 'o'
            count, j = verify_letter(Key, char2, count, j, Big)
            Key = Key.replace('o', '')
            size_key = len(Key)
        else:
            break
    return count, j


def main():
    j = 0
    size_key = len(Key)
    Big = "roygbv" * (6 * size_key)
    count = 0
    char = ""
    char2 = ""

    count, j = sort_key(size_key, Key, char2, count, j, Big)
    print(count) 

main()