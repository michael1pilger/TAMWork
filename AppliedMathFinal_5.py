def find_highest_net_prob_path(markov_chain_matrix, start, end):
    import math

    num_states = len(markov_chain_matrix)

    max_prob = [-math.inf] * num_states  # Log probabilities for numerical stability
    parent = [-1] * num_states

    log_matrix = [[math.log(p) if p > 0 else -math.inf for p in row] for row in markov_chain_matrix]

    max_prob[start] = 0  

    for _ in range(num_states - 1):
        for i in range(num_states):
            for j in range(num_states):
                if log_matrix[i][j] > -math.inf and max_prob[i] + log_matrix[i][j] > max_prob[j]:
                    max_prob[j] = max_prob[i] + log_matrix[i][j]
                    parent[j] = i

    if max_prob[end] == -math.inf:
        return 0, None

    path = []
    current = end
    while current != -1:
        path.append(current)
        current = parent[current]

    path.reverse()

    net_probability = math.exp(max_prob[end])

    return net_probability, path

def main():
    import os

    file_path = "final_exam_problem_5_test_data_3.txt"

    if not os.path.exists(file_path):
        print("Matrix file not found.")
        return

    with open(file_path, 'r') as file:
        markov_chain_matrix = [
            [float(value) for value in line.strip().split(',')] for line in file
        ]

    try:
        start_state = int(input("Enter the start state (0-indexed): ").strip())
        end_state = int(input("Enter the end state (0-indexed): ").strip())
    except ValueError:
        print("Invalid input. Please enter integers for the states.")
        return

    num_states = len(markov_chain_matrix)
    if start_state < 0 or start_state >= num_states or end_state < 0 or end_state >= num_states:
        print("Start or end state is out of bounds.")
        return

    probability, path = find_highest_net_prob_path(markov_chain_matrix, start_state, end_state)

    if path:
        print(f"Maximum Probability: {probability}")
        print(f"Path: {path}")
    else:
        print("No path exists between the specified states.")

if __name__ == "__main__":
    main()
