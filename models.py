from dataclasses import dataclass


@dataclass
class Item:
    """Representa um item com peso e valor para o problema da mochila."""

    weight: int
    value: int


@dataclass
class KnapsackSolution:
    """Armazena o resultado da resolução do problema da mochila."""

    total_value: int
    selected_items: list[int]
