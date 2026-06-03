from reader import read_file
from solver import solve


def main():
    """
    Executa o solver da mochila para todas as instâncias do diretório input/.
    """
    instances = [
        "input/mochila01.txt",
        "input/mochila02.txt",
        "input/mochila1000.txt",
        "input/mochila2500.txt",
        "input/mochila5000.txt",
    ]

    for path in instances:
        try:
            items, capacity = read_file(path)
            solution = solve(items, capacity)
        except (FileNotFoundError, ValueError) as e:
            print(f"Erro ao processar {path}: {e}")
            continue

        print(f"instância: {path.split('/')[-1]}")
        print(f"valor : {solution.total_value}")
        print(f"produtos escolhidos : {', '.join(map(str, solution.selected_items))}")
        print("-" * 30)


if __name__ == "__main__":
    main()
