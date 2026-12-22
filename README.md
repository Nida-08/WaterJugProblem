
# Water Jug Problem Using BFS

## Project Description
This project solves the Water Jug Problem using Python and the Breadth-First Search (BFS) algorithm.

It uses three water jugs with capacities of 8 litres, 5 litres, and 3 litres.

The objective is to reach the goal state where the first jug contains 4 litres, the second jug contains 4 litres, and the third jug is empty.

## Initial State
(8, 0, 0)

## Goal State
(4, 4, 0)

## Algorithm Used
Breadth-First Search (BFS)

BFS explores possible states level by level using a queue and finds the shortest path to the goal.

## Features
- Represents water quantities as states.
- Generates possible pouring operations.
- Uses BFS to search for the solution.
- Prevents repeated states using a visited set.
- Displays the complete solution path.

## Technologies Used
- Python
- Collections module
- Deque data structure
- BFS algorithm

## How to Run

1. Install Python.
2. Download or clone this repository.
3. Open the project folder in the terminal.
4. Run:

   python water_jug.py

## Expected Result

The program finds the following solution:

(8, 0, 0)
(3, 5, 0)
(3, 2, 3)
(6, 2, 0)
(6, 0, 2)
(1, 5, 2)
(1, 4, 3)
(4, 4, 0)

## Learning Outcomes
- Understanding state-space representation.
- Learning Breadth-First Search.
- Working with Python queues.
- Understanding problem-solving through search algorithms.
