
import random
import math

N = 8

# Calculate the number of attacking queen pairs
def calculate_cost(state):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):
            # Same row or same diagonal
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts


# Generate a random neighbouring state
def get_neighbor(state):
    new_state = state.copy()

    column = random.randint(0, N - 1)
    new_row = random.randint(0, N - 1)

    while new_row == new_state[column]:
        new_row = random.randint(0, N - 1)

    new_state[column] = new_row

    return new_state


# Simulated Annealing algorithm
def simulated_annealing():

    print("SIMULATED ANNEALING - 8 QUEENS PROBLEM")
    print("--------------------------------------")

    max_restarts = 100

    for restart in range(max_restarts):

        # Initial random state
        current = [random.randint(0, N - 1) for _ in range(N)]
        current_cost = calculate_cost(current)

        temperature = 10.0
        cooling_rate = 0.99

        while temperature > 0.001:

            if current_cost == 0:
                print("\nSolution Found!")
                print("Number of restarts:", restart + 1)
                print("Final Cost:", current_cost)
                display_board(current)
                return

            # Generate random neighbour
            next_state = get_neighbor(current)
            next_cost = calculate_cost(next_state)

            # Difference in energy
            delta = current_cost - next_cost

            # Accept better solution
            if delta > 0:
                current = next_state
                current_cost = next_cost

            # Sometimes accept a worse solution
            else:
                probability = math.exp(delta / temperature)

                if random.random() < probability:
                    current = next_state
                    current_cost = next_cost

            # Decrease temperature
            temperature *= cooling_rate

    print("\nSolution not found. Try running again.")


# Display chessboard
def display_board(state):

    print("\nFinal Chessboard:\n")

    for row in range(N):
        for col in range(N):
            if state[col] == row:
                print(" Q ", end="")
            else:
                print(" . ", end="")
        print()


# Main program
if __name__ == "__main__":
    simulated_annealing()

    print("\n1WA24CS316 - TRIPTI KUMARI")
