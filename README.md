# Problema da Mochila — Programação Dinâmica

Implementação de uma solução de **Programação Dinâmica** para o
[Problema da Mochila 0/1](https://pt.wikipedia.org/wiki/Problema_da_mochila)
(Knapsack Problem), desenvolvida como atividade da disciplina
*Estrutura de Dados e Complexidade de Algoritmos* do
Centro de Informática da **Universidade Federal da Paraíba (UFPB)**.

## Definição do Problema

Dado um conjunto de objetos `O`, deseja-se selecionar um subconjunto
`S ⊆ O` tal que:

- A soma dos pesos dos objetos selecionados **não ultrapasse** a
  capacidade `M` da mochila:  
  `∑ pi ≤ M, i ∈ S`
- O valor total obtido seja **máximo**:  
  `max ∑ vi, i ∈ S`

Cada objeto pode ser **incluído uma única vez** (mochila 0/1).

## Estrutura do Projeto

```
├── main.py              # Orquestração: itera as instâncias e exibe os resultados
├── models.py            # Dataclasses: Item e KnapsackSolution
├── reader.py            # Leitura e parsing dos arquivos de entrada
├── solver.py            # Algoritmo DP + backtracking
├── input/
│   ├── mochila01.txt    # 7 itens, capacidade 23
│   ├── mochila02.txt    # 4 itens, capacidade 30
│   ├── mochila1000.txt  # 1000 itens, capacidade 12811
│   ├── mochila2500.txt  # 2500 itens, capacidade 31896
│   └── mochila5000.txt  # 5000 itens, capacidade 62862
└── README.md
```

### Módulos

| Módulo | Função | Responsabilidade |
|---|---|---|
| `models.py` | `Item` | Representa um item com `weight` e `value` |
| `models.py` | `KnapsackSolution` | Armazena o resultado (`total_value` + `selected_items`) |
| `reader.py` | `read_file(path)` | Lê e faz o parsing do arquivo de instância |
| `solver.py` | `solve(items, capacity)` | Executa o algoritmo de programação dinâmica |
| `main.py` | `main()` | Coordena o fluxo para todas as instâncias |

## Formato dos Arquivos de Entrada

```
n M
p1 v1
p2 v2
...
pn vn
```

- `n`: quantidade de objetos
- `M`: capacidade da mochila
- `pi`: peso do objeto `i`
- `vi`: valor do objeto `i`

### Exemplo

```
4 30
13 23
23 29
17 27
19 25
```

## Como Executar

```bash
python3 main.py
```

Saída esperada para as instâncias pequenas:

```
instância: mochila01.txt
valor : 107
produtos escolhidos : 1, 2, 6, 7
------------------------------
instância: mochila02.txt
valor : 130
produtos escolhidos : 2, 3
------------------------------
```

> **Nota:** As instâncias com 2500 e 5000 itens podem levar alguns
> minutos devido ao tamanho da tabela DP (`n × M`).

## Algoritmo

A solução utiliza **Programação Dinâmica** com uma tabela `dp[n+1][M+1]`,
onde `dp[i][w]` armazena o valor máximo obtido considerando os primeiros
`i` itens com capacidade `w`.

### Recorrência

```
dp[i][w] = max(dp[i-1][w], dp[i-1][w - pi] + vi)  se pi ≤ w
dp[i][w] = dp[i-1][w]                               caso contrário
```

Após preencher a tabela, um **backtracking** percorre a tabela de trás
para frente para identificar quais itens foram selecionados.

### Complexidade

- **Tempo:** `O(n × M)` — pseudopolinomial
- **Espaço:** `O(n × M)`
