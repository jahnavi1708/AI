# Assignment 3: Search Algorithms

## Project Overview

This assignment implements and explores different AI search algorithms and problem-solving techniques using Python.

It covers shortest-path finding, heuristic search, dynamic obstacle avoidance, route planning, and constraint satisfaction through graph coloring.

## Tasks Included

### Task 1: Dijkstra's Algorithm
- Implements Dijkstra's shortest-path algorithm.
- Finds the shortest route in a weighted graph.
- Calculates the minimum path cost.

### Task 2: A* Search with Static Obstacles
- Implements A* search using Manhattan distance.
- Generates grids with different obstacle densities.
- Compares pathfinding performance under low, medium, and high obstacle densities.
- Calculates path length, execution time, and path efficiency.
- Generates path visualization plots.

### Task 3: A* Search with Dynamic Obstacles
- Simulates a UGV navigating through a changing environment.
- Handles moving obstacles.
- Replans the path when the environment changes.
- Visualizes the navigation process.

### Task 4: A* Route Finding Between Cities
- Implements A* search on a weighted city graph.
- Finds an optimal route between a starting city and destination.
- Calculates total travel distance.

### Task 5: Telangana District Map Coloring
- Models districts as vertices in a graph.
- Represents neighboring districts through edges.
- Uses backtracking to assign colors.
- Applies the Minimum Remaining Values (MRV) heuristic and degree-based tie-breaking.
- Ensures adjacent districts receive different colors.

## Technologies Used

- Python
- NumPy
- Matplotlib
- NetworkX
- Heapq
- Pathlib

## Project Structure

```text
Assignment_3_Search_Algorithms/
│
├── TASK1.py
├── TASK2.py
├── TASK3.py
├── TASK4.py
├── TASK5.py
│
├── requirements.txt
├── README.md
│
└── outputs/
    ├── task1_dijkstra_result.txt
    ├── task2_static_obstacle_results.csv
    ├── task2_low_path.png
    ├── task2_medium_path.png
    ├── task2_high_path.png
    ├── task3_dynamic_obstacle_results.txt
    ├── task3_dynamic_obstacles.png
    ├── task4_astar_route_result.txt
    ├── task5_map_coloring_result.txt
    └── task5_district_graph_coloring.png
```

*The outputs folder is generated automatically when the programs are executed.*

## Installation

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

## Requirements

```text
numpy
matplotlib
networkx
```

## How to Run

Execute each task independently from the VS Code terminal:

```bash
python TASK1.py
python TASK2.py
python TASK3.py
python TASK4.py
python TASK5.py
```

The programs save their generated results and visualizations in the `outputs/` directory.

## Algorithms and Concepts

| Task | Algorithm / Concept |
|---|---|
| Task 1 | Dijkstra's Shortest Path |
| Task 2 | A* Search |
| Task 3 | Dynamic A* Search and Replanning |
| Task 4 | A* Route Finding |
| Task 5 | Constraint Satisfaction Problem and Backtracking |

## Notes

- Task 2 uses randomly generated obstacle grids, so a path may not exist for every density.
- Task 4 uses a zero heuristic to guarantee an optimal route for the supplied non-negative weighted graph. This makes its behavior equivalent to Dijkstra's algorithm.
- Task 5 produces a schematic district graph coloring. The adjacency data should be verified against authoritative geographical boundaries before treating it as an accurate representation of Telangana.

## Conclusion

This assignment demonstrates how AI search algorithms and constraint satisfaction techniques can solve pathfinding, navigation, route optimization, and graph-coloring problems.
