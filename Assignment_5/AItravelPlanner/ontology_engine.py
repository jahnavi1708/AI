
from pathlib import Path
import rdflib

# Retain RDF literal lexical values.
# This avoids conversion failures from malformed dateTime values.
rdflib.NORMALIZE_LITERALS = False

from rdflib import Graph, Namespace, RDF, RDFS, OWL, Literal


ROOT = Path(__file__).resolve().parent
ONTOLOGY_DIR = ROOT / "ontologies"

EXT = Namespace("https://example.org/travel-planner#")


def build_graph():

    graph = Graph()
    graph.bind("ext", EXT)

    ONTOLOGY_DIR.mkdir(exist_ok=True)

    # Optional downloaded ontologies.
    optional_files = [
        ("foodon.owl", "xml"),
        ("wine.rdf", "xml"),
        ("food.rdf", "xml")
    ]

    print("\nLoading available ontologies...")

    for filename, file_format in optional_files:

        path = ONTOLOGY_DIR / filename

        if not path.is_file():
            print(f"Skipping missing optional file: {filename}")
            continue

        try:

            with path.open("rb") as source:
                graph.parse(
                    source=source,
                    format=file_format
                )

            print(f"Loaded: {filename}")

        except Exception as error:

            print(f"Skipped invalid optional file {filename}: {error}")

    # Required local Turtle extension.
    turtle_path = (
        ONTOLOGY_DIR / "travel_food_pairing_extension.ttl"
    )

    if not turtle_path.is_file():
        raise FileNotFoundError(
            "Turtle ontology missing. Run "
            "python download_knowledge.py first."
        )

    with turtle_path.open("r", encoding="utf-8") as source:
        graph.parse(
            source=source,
            format="turtle"
        )

    print("Loaded local Turtle ontology.")
    print("Total RDF triples:", len(graph))

    return graph


# Compatibility with earlier code.
def load_knowledge_graph():
    return build_graph()


def pairing_recommendations(graph, wine_name):

    query = """
    PREFIX ext: <https://example.org/travel-planner#>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

    SELECT DISTINCT ?breadLabel
    WHERE {
        ?bread ext:pairsWellWith ?wine .
        ?wine rdfs:label ?wineLabel .
        ?bread rdfs:label ?breadLabel .

        FILTER(
            LCASE(STR(?wineLabel)) =
            LCASE(STR(?requestedWine))
        )
    }
    ORDER BY ?breadLabel
    """

    try:

        results = graph.query(
            query,
            initBindings={
                "requestedWine": Literal(wine_name.strip())
            }
        )

        return sorted({
            str(row.breadLabel)
            for row in results
        })

    except Exception as error:

        print("Pairing query failed:", error)
        return []


def food_hierarchy(graph):

    query = """
    PREFIX ext: <https://example.org/travel-planner#>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

    SELECT DISTINCT ?childLabel ?parentLabel
    WHERE {
        ?child rdfs:subClassOf ?parent .
        ?child rdfs:label ?childLabel .
        ?parent rdfs:label ?parentLabel .

        FILTER(
            STRSTARTS(
                STR(?child),
                "https://example.org/travel-planner#"
            )
        )
    }
    ORDER BY ?parentLabel ?childLabel
    """

    try:

        return [
            (str(row.childLabel), str(row.parentLabel))
            for row in graph.query(query)
        ]

    except Exception as error:

        print("Hierarchy query failed:", error)
        return []


def ontology_stats(graph):

    classes = set(
        graph.subjects(RDF.type, OWL.Class)
    )

    properties = set(
        graph.subjects(RDF.type, OWL.ObjectProperty)
    )

    return {
        "triples": len(graph),
        "classes": len(classes),
        "object_properties": len(properties)
    }


if __name__ == "__main__":

    print("\nTESTING ONTOLOGY ENGINE")
    print("=" * 45)

    g = build_graph()

    print("\nGRAPH STATISTICS")
    print(ontology_stats(g))

    print("\nBREAD AND WINE PAIRINGS")

    for wine in [
        "Chardonnay",
        "Sauvignon Blanc",
        "Pinot Noir",
        "Cabernet Sauvignon"
    ]:

        print(
            wine,
            "->",
            pairing_recommendations(g, wine)
        )

    print("\nFOOD HIERARCHY")

    for child, parent in food_hierarchy(g):
        print(f"{child} -> {parent}")

    print("\nONTOLOGY TEST COMPLETED")
