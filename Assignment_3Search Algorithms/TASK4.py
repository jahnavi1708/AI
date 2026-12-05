
from pathlib import Path
import heapq

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

GRAPH = {
    "Delhi": {
        "Jaipur": 280,
        "Agra": 230,
        "Lucknow": 550
    },
    "Jaipur": {
        "Delhi": 280,
        "Ahmedabad": 670,
        "Agra": 240
    },
    "Agra": {
        "Delhi": 230,
        "Jaipur": 240,
        "Lucknow": 330
    },
    "Lucknow": {
        "Delhi": 550,
        "Agra": 330,
        "Patna": 530
    },
    "Ahmedabad": {
        "Jaipur": 670,
        "Mumbai": 530
    },
    "Mumbai": {
        "Ahmedabad": 530,
        "Pune": 150
    },
    "Pune": {
        "Mumbai": 150,
        "Hyderabad": 560
    },
    "Hyderabad": {
        "Pune": 560,
        "Bengaluru": 570,
        "Vijayawada": 275
    },
    "Bengaluru": {
        "Hyderabad": 570,
        "Chennai": 350
    },
    "Chennai": {
        "Bengaluru": 350,
        "Vijayawada": 450
    },
    "Vijayawada": {
        "Hyderabad": 275,
        "Chennai": 450,
        "Visakhapatnam": 350
    },
    "Visakhapatnam": {
        "Vijayawada": 350
    },
    "Patna": {
        "Lucknow": 530
    }
}


def heuristic(city, goal):
    """
    Zero heuristic.
    It is admissible and consistent for non-negative edge costs.
    """
    return 0


def a_star(start, goal):

    if start not in GRAPH or goal not in GRAPH:
        raise ValueError("Unknown city.")

    open_list = [
        (heuristic(start, goal), 0, start)
    ]

    came_from = {}

    g_cost = {
        city: float("inf") for city in GRAPH
    }

    g_cost[start] = 0

    while open_list:

        _, current_cost, current = heapq.heappop(open_list)

        if current_cost != g_cost[current]:
            continue

        if current == goal:

            path = [current]

            while current in came_from:
                current = came_from[current]
                path.append(current)

            return path[::-1], current_cost

        for neighbor, distance in GRAPH[current].items():

            if distance < 0:
                raise ValueError("Negative road distances are not allowed.")

            new_cost = current_cost + distance

            if new_cost < g_cost[neighbor]:

                g_cost[neighbor] = new_cost
                came_from[neighbor] = current

                f_cost = new_cost + heuristic(neighbor, goal)

                heapq.heappush(
                    open_list,
                    (f_cost, new_cost, neighbor)
                )

    return None, float("inf")


def main():

    print("\nAVAILABLE CITIES")
    print("-" * 40)

    print(", ".join(GRAPH.keys()))

    start = input("\nEnter starting city: ").strip().title()
    goal = input("Enter destination city: ").strip().title()

    if start not in GRAPH or goal not in GRAPH:

        result = "Invalid city. Please select from the available cities."

    else:

        path, distance = a_star(start, goal)

        if path is None:

            result = "No route found."

        else:

            result = (
                f"Optimal Route: {' -> '.join(path)}\n"
                f"Total Road Distance: {distance} km"
            )

    print("\n" + result)

    output_file = OUTPUT_DIR / "task4_astar_route_result.txt"

    output_file.write_text(
        result + "\n",
        encoding="utf-8"
    )

    print("\nResult saved in:", output_file)


if __name__ == "__main__":
    main()
