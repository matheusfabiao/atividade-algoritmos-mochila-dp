from models import Item


def read_file(path: str) -> tuple[list[Item], int]:
    """Lê um arquivo de instância do problema da mochila e retorna os itens e a capacidade.

    O arquivo deve conter na primeira linha a quantidade de itens e a capacidade,
    seguidas por n linhas com peso e valor de cada item.

    Argumentos:
        path: Caminho para o arquivo de instância.

    Retorna:
        Uma tupla contendo a lista de itens e a capacidade da mochila.

    Levanta:
        FileNotFoundError: Se o arquivo não for encontrado.
        ValueError: Se o arquivo estiver vazio.
    """
    try:
        with open(path, "r") as f:
            data = f.read().split()
    except FileNotFoundError:
        raise FileNotFoundError(f"Arquivo '{path}' não encontrado.")

    if not data:
        raise ValueError("Arquivo vazio.")

    n = int(data[0])
    capacity = int(data[1])

    items = []
    idx = 2
    for _ in range(n):
        weight = int(data[idx])
        value = int(data[idx + 1])
        items.append(Item(weight, value))
        idx += 2

    return items, capacity
