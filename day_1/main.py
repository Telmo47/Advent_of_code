def read_input(filename: str) -> list[str]:
    """Lê o ficheiro e devolve uma lista com as linhas limpas."""
    with open(filename, 'r') as file:
        return [line.strip() for line in file]


def count_frequencies(items: list[str]) -> dict[str, int]:
    """Conta quantas vezes cada item aparece e devolve um dicionário."""
    frequencies = {}
    for item in items:
        if item in frequencies:
            frequencies[item] += 1
        else:
            frequencies[item] = 1
    return frequencies


def solve_part_1(frequencies: dict[str, int]) -> int:
    """Encontra os 3 elementos mais frequentes e multiplica-os."""
   
    freq_copy = frequencies.copy()
    result = 1
    
    for _ in range(3):
        top_key = max(freq_copy, key=freq_copy.get)
        result *= int(top_key)
        del freq_copy[top_key]
        
    return result


def solve_part_2(frequencies: dict[str, int]) -> int:
    """Encontra os 3 elementos menos frequentes e multiplica-os."""
    freq_copy = frequencies.copy()
    result = 1
    
    for _ in range(3):
        bottom_key = min(freq_copy, key=freq_copy.get)
        result *= int(bottom_key)
        del freq_copy[bottom_key]
        
    return result


def main() -> None:
    lines = read_input('input.txt')
    frequencies = count_frequencies(lines)
    
    part_1_answer = solve_part_1(frequencies)
    part_2_answer = solve_part_2(frequencies)
    
    print(f"Parte 1: {part_1_answer}")
    print(f"Parte 2: {part_2_answer}")


if __name__ == "__main__":
    main()