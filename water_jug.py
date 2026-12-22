
from collections import deque

# Jug capacities
capacities = (8, 5, 3)

# Initial and goal states
start = (8, 0, 0)
goal = (4, 4, 0)


# Generate possible next states
def get_next_states(state):
    next_states = []

    for i in range(3):
        for j in range(3):

            if i == j:
                continue

            # Calculate pouring amount
            amount = min(
                state[i],
                capacities[j] - state[j]
            )

            if amount > 0:
                new_state = list(state)

                new_state[i] -= amount
                new_state[j] += amount

                next_states.append(tuple(new_state))

    return next_states
def bfs():
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path

        for next_state in get_next_states(state):

            if next_state not in visited:
                visited.add(next_state)

                queue.append(
                    (next_state, path + [next_state])
                )

    return None

# Find and display the solution
solution = bfs()

if solution:
    print("Water Jug Problem - BFS Solution")
    print("--------------------------------")

    for step, state in enumerate(solution):
        print(f"Step {step}: {state}")

    print("\nGoal reached successfully!")

else:
    print("No solution found.")