
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

RAW_GRAPH = {
    "Adilabad": {
        "Nirmal", "Komaram Bheem Asifabad", "Mancherial"
    },
    "Komaram Bheem Asifabad": {
        "Adilabad", "Mancherial"
    },
    "Mancherial": {
        "Adilabad", "Komaram Bheem Asifabad",
        "Peddapalli", "Jagtial"
    },
    "Nirmal": {
        "Adilabad", "Nizamabad", "Kamareddy", "Jagtial"
    },
    "Nizamabad": {
        "Nirmal", "Kamareddy", "Jagtial"
    },
    "Kamareddy": {
        "Nizamabad", "Nirmal", "Siddipet", "Rajanna Sircilla"
    },
    "Jagtial": {
        "Nirmal", "Nizamabad", "Mancherial",
        "Peddapalli", "Rajanna Sircilla"
    },
    "Peddapalli": {
        "Mancherial", "Jagtial",
        "Jayashankar Bhupalpally", "Karimnagar"
    },
    "Rajanna Sircilla": {
        "Jagtial", "Kamareddy", "Karimnagar", "Siddipet"
    },
    "Karimnagar": {
        "Peddapalli", "Rajanna Sircilla",
        "Siddipet", "Hanamkonda"
    },
    "Siddipet": {
        "Kamareddy", "Rajanna Sircilla", "Karimnagar",
        "Hanamkonda", "Jangaon", "Yadadri Bhuvanagiri"
    },
    "Jayashankar Bhupalpally": {
        "Peddapalli", "Mulugu", "Warangal", "Mahabubabad"
    },
    "Mulugu": {
        "Jayashankar Bhupalpally",
        "Warangal", "Bhadradri Kothagudem"
    },
    "Warangal": {
        "Jayashankar Bhupalpally",
        "Mulugu", "Hanamkonda", "Mahabubabad"
    },
    "Hanamkonda": {
        "Warangal", "Karimnagar", "Siddipet", "Jangaon"
    },
    "Jangaon": {
        "Siddipet", "Hanamkonda",
        "Yadadri Bhuvanagiri", "Suryapet"
    },
    "Yadadri Bhuvanagiri": {
        "Siddipet", "Jangaon", "Nalgonda",
        "Suryapet", "Medchal-Malkajgiri"
    },
    "Nalgonda": {
        "Yadadri Bhuvanagiri", "Suryapet", "Nagarkurnool"
    },
    "Suryapet": {
        "Jangaon", "Yadadri Bhuvanagiri",
        "Nalgonda", "Khammam"
    },
    "Khammam": {
        "Suryapet", "Bhadradri Kothagudem", "Mahabubabad"
    },
    "Bhadradri Kothagudem": {
        "Khammam", "Mulugu", "Mahabubabad"
    },
    "Mahabubabad": {
        "Warangal", "Jayashankar Bhupalpally",
        "Khammam", "Bhadradri Kothagudem"
    },
    "Nagarkurnool": {
        "Nalgonda", "Wanaparthy", "Mahabubnagar"
    },
    "Mahabubnagar": {
        "Nagarkurnool", "Wanaparthy", "Narayanpet"
    },
    "Wanaparthy": {
        "Nagarkurnool", "Mahabubnagar", "Jogulamba Gadwal"
    },
    "Jogulamba Gadwal": {
        "Wanaparthy", "Narayanpet"
    },
    "Narayanpet": {
        "Mahabubnagar", "Jogulamba Gadwal", "Vikarabad"
    },
    "Vikarabad": {
        "Narayanpet", "Sangareddy", "Rangareddy"
    },
    "Sangareddy": {
        "Vikarabad", "Medak", "Kamareddy", "Rangareddy"
    },
    "Medak": {
        "Sangareddy", "Kamareddy", "Siddipet"
    },
    "Rangareddy": {
        "Vikarabad", "Sangareddy",
        "Medchal-Malkajgiri", "Hyderabad"
    },
    "Medchal-Malkajgiri": {
        "Rangareddy", "Yadadri Bhuvanagiri", "Hyderabad"
    },
    "Hyderabad": {
        "Rangareddy", "Medchal-Malkajgiri"
    }
}

# Make the graph undirected and ensure all neighbor names exist.
GRAPH = {
    district: set(neighbors)
    for district, neighbors in RAW_GRAPH.items()
}

for district, neighbors in list(GRAPH.items()):
    for neighbor in neighbors:

        if neighbor not in GRAPH:
            raise ValueError(
                f"Unknown district referenced: {neighbor}"
            )

        GRAPH[neighbor].add(district)


COLORS = ["Red", "Green", "Blue", "Yellow"]


def is_safe(district, color, assignment):

    for neighbor in GRAPH[district]:

        if assignment.get(neighbor) == color:
            return False

    return True


def select_unassigned(assignment):
    """
    MRV: Select district with the fewest legal colors.
    Degree heuristic: Break ties using the highest degree.
    """

    candidates = [
        district
        for district in GRAPH
        if district not in assignment
    ]

    def priority(district):

        available_colors = sum(
            1 for color in COLORS
            if is_safe(district, color, assignment)
        )

        return (
            available_colors,
            -len(GRAPH[district])
        )

    return min(candidates, key=priority)


def map_coloring(assignment):

    if len(assignment) == len(GRAPH):
        return True

    district = select_unassigned(assignment)

    for color in COLORS:

        if is_safe(district, color, assignment):

            assignment[district] = color

            if map_coloring(assignment):
                return True

            del assignment[district]

    return False


def validate_coloring(assignment):

    if len(assignment) != len(GRAPH):
        return False

    for district in GRAPH:

        for neighbor in GRAPH[district]:

            if assignment[district] == assignment[neighbor]:
                return False

    return True


def generate_graph(assignment):

    graph = nx.Graph()

    for district, neighbors in GRAPH.items():

        for neighbor in neighbors:
            graph.add_edge(district, neighbor)

    positions = nx.spring_layout(
        graph,
        seed=12,
        k=1.0
    )

    color_lookup = {
        "Red": "#e76f51",
        "Green": "#2a9d8f",
        "Blue": "#457b9d",
        "Yellow": "#e9c46a"
    }

    node_colors = [
        color_lookup[assignment[district]]
        for district in graph.nodes()
    ]

    fig, ax = plt.subplots(figsize=(15, 12))

    nx.draw_networkx(
        graph,
        positions,
        ax=ax,
        node_color=node_colors,
        node_size=850,
        font_size=6.5,
        width=0.8,
        edge_color="gray"
    )

    ax.set_title(
        "Telangana District Graph Coloring (Schematic)"
    )

    ax.axis("off")
    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "task5_district_graph_coloring.png",
        dpi=180
    )

    plt.close(fig)


def main():

    assignment = {}

    print("\nTELANGANA DISTRICT MAP COLORING")
    print("=" * 40)

    success = map_coloring(assignment)

    if not success:

        result = "No valid coloring found using four colors."

        print(result)

    else:

        valid = validate_coloring(assignment)

        lines = [
            "TELANGANA DISTRICT GRAPH COLORING",
            "=" * 40
        ]

        for district in sorted(assignment):

            lines.append(
                f"{district:30} : {assignment[district]}"
            )

        lines.append("")
        lines.append(
            f"Total districts colored: {len(assignment)}"
        )

        lines.append(
            f"Colors used: {len(set(assignment.values()))}"
        )

        lines.append(
            f"Solution valid: {valid}"
        )

        lines.append(
            "Note: This is a schematic graph based on the "
            "supplied adjacency assumptions, not an "
            "authoritative geographical boundary map."
        )

        result = "\n".join(lines)

        print(result)

        generate_graph(assignment)

    output_file = OUTPUT_DIR / "task5_map_coloring_result.txt"

    output_file.write_text(
        result + "\n",
        encoding="utf-8"
    )

    print("\nResults saved in:", OUTPUT_DIR)


if __name__ == "__main__":
    main()
