
# WEEK 10 - ARTIFICIAL INTELLIGENCE
# Alpha-Beta Pruning Algorithm
# 1WA24CS316 - TRIPTI KUMARI

pruned_nodes = []


def alpha_beta(node, alpha, beta, maximizing):
    global pruned_nodes

    # If node is a leaf, return its value
    if isinstance(node, int):
        print("Evaluating leaf:", node)
        return node

    if maximizing:
        value = float('-inf')

        for i, child in enumerate(node):
            value = max(value, alpha_beta(child, alpha, beta, False))
            alpha = max(alpha, value)

            if alpha >= beta:
                remaining = node[i + 1:]
                pruned_nodes.extend(remaining)
                print("MAX pruning:", remaining)
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):
            value = min(value, alpha_beta(child, alpha, beta, True))
            beta = min(beta, value)

            if beta <= alpha:
                remaining = node[i + 1:]
                pruned_nodes.extend(remaining)
                print("MIN pruning:", remaining)
                break

        return value


# Game tree from the Week 10 PPT
# Root is MAX, next level is MIN

game_tree = [
    [
        [10, 9],
        [14, 18]
    ],
    [
        [5, 4],
        [50, 3]
    ]
]


print("=" * 45)
print("       ALPHA-BETA PRUNING")
print("=" * 45)

result = alpha_beta(
    game_tree,
    float('-inf'),
    float('inf'),
    True
)

print("\nFinal Root Value:", result)
print("Optimal Path: Root -> Left -> Left -> 10")

print("\nPruned Nodes:")
for node in pruned_nodes:
    print(node)

print("\nOptimal Value:", result)
print("Alpha-Beta Pruning Completed Successfully!")

print("\n1WA24CS316 - TRIPTI KUMARI")

# WEEK 10 - ARTIFICIAL INTELLIGENCE
# Alpha-Beta Pruning Algorithm
# 1WA24CS316 - TRIPTI KUMARI

pruned_nodes = []


def alpha_beta(node, alpha, beta, maximizing):
    global pruned_nodes

    # If node is a leaf, return its value
    if isinstance(node, int):
        print("Evaluating leaf:", node)
        return node

    if maximizing:
        value = float('-inf')

        for i, child in enumerate(node):
            value = max(value, alpha_beta(child, alpha, beta, False))
            alpha = max(alpha, value)

            if alpha >= beta:
                remaining = node[i + 1:]
                pruned_nodes.extend(remaining)
                print("MAX pruning:", remaining)
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):
            value = min(value, alpha_beta(child, alpha, beta, True))
            beta = min(beta, value)

            if beta <= alpha:
                remaining = node[i + 1:]
                pruned_nodes.extend(remaining)
                print("MIN pruning:", remaining)
                break

        return value


# Game tree from the Week 10 PPT
# Root is MAX, next level is MIN

game_tree = [
    [
        [10, 9],
        [14, 18]
    ],
    [
        [5, 4],
        [50, 3]
    ]
]


print("=" * 45)
print("       ALPHA-BETA PRUNING")
print("=" * 45)

result = alpha_beta(
    game_tree,
    float('-inf'),
    float('inf'),
    True
)

print("\nFinal Root Value:", result)
print("Optimal Path: Root -> Left -> Left -> 10")

print("\nPruned Nodes:")
for node in pruned_nodes:
    print(node)

print("\nOptimal Value:", result)
print("Alpha-Beta Pruning Completed Successfully!")

print("\n1WA24CS316 - TRIPTI KUMARI")
