def parse(filename: str) -> list[str]:
    with open(filename, 'r') as file:
        return [line.strip() for line in file]

def main():
    l = 1
    count = 0
    row = 0
    col = 0
    char = '#'
    lines = parse('input.txt')
    print(lines)
    count = verify_tree(row, col, lines, char, count)
    print(count)


    
def verify_tree(row, col, lines, char, count):

    for col in range(len(lines[0])):
        for row in range(len(lines)):
            if lines[row][col] == char:
                count = part_2(row, col, lines, char, count)
    return count

#part 1

def part_1(row, col, lines, char, count):
    l = 1
    while row + l < len(lines) and col + l < len(lines[0]):
        if char == lines[row + l][col]:
            if char == lines[row][col + l]:
                if char == lines[row + l][col + l]:
                    count = count + 1
        l = l+1
    return count

#part 2

def part_2(row, col, lines, char, count):
    for dr in range(len(lines)):
        for dc in range(1, len(lines[0])):
            if row + dr + dc < len(lines) and col + dc < len(lines[0]) and col - dr >= 0:
                if char == lines[row + dr ][col + dc]:
                    if char == lines[row + dc][col - dr]:
                        if char == lines[row + dr+dc][col + dc-dr]:
                            count = count + 1

    return count
                                
main()