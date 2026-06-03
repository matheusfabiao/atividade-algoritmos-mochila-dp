from models import Item, KnapsackSolution


def solve(items: list[Item], capacity: int) -> KnapsackSolution:
    """Resolve o problema da mochila 0/1 usando programação dinâmica.

    Constrói uma tabela DP onde dp[i][w] representa o valor máximo obtido
    considerando os primeiros i itens com capacidade w. Após preencher a
    tabela, realiza o backtracking para identificar quais itens foram
    selecionados.

    Argumentos:
        items: Lista de itens disponíveis.
        capacity: Capacidade máxima da mochila.

    Retorna:
        Um objeto KnapsackSolution com o valor total e os índices dos itens escolhidos.
    """
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if items[i - 1].weight <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - items[i - 1].weight] + items[i - 1].value,
                )
            else:
                dp[i][w] = dp[i - 1][w]

    max_value = dp[n][capacity]
    w = capacity
    selected_items = []

    for i in range(n, 0, -1):
        if max_value <= 0:
            break
        if max_value == dp[i - 1][w]:
            continue
        selected_items.append(i)
        max_value -= items[i - 1].value
        w -= items[i - 1].weight

    selected_items.reverse()

    return KnapsackSolution(
        total_value=dp[n][capacity],
        selected_items=selected_items,
    )
