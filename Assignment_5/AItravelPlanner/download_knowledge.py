
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent
ONTOLOGY_DIR = ROOT / "ontologies"
DATA_DIR = ROOT / "data"

ONTOLOGY_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)

HEADERS = {
    "User-Agent": "AITravelPlanner/1.0 (academic project)"
}

# Project-specific Turtle ontology.
# This is generated automatically, not manually.

TURTLE_CONTENT = """
@prefix : <https://example.org/travel-planner#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

<https://example.org/travel-planner>
    a owl:Ontology ;
    rdfs:label "AI Travel Planner Food and Wine Extension" .

# Food hierarchy

:Bread a owl:Class ;
    rdfs:label "Bread" .

:Sourdough a owl:Class ;
    rdfs:subClassOf :Bread ;
    rdfs:label "Sourdough" .

:Baguette a owl:Class ;
    rdfs:subClassOf :Bread ;
    rdfs:label "Baguette" .

:RyeBread a owl:Class ;
    rdfs:subClassOf :Bread ;
    rdfs:label "Rye Bread" .

:WholeGrainBread a owl:Class ;
    rdfs:subClassOf :Bread ;
    rdfs:label "Whole Grain Bread" .

# Wine hierarchy

:Wine a owl:Class ;
    rdfs:label "Wine" .

:RedWine a owl:Class ;
    rdfs:subClassOf :Wine ;
    rdfs:label "Red Wine" .

:WhiteWine a owl:Class ;
    rdfs:subClassOf :Wine ;
    rdfs:label "White Wine" .

# Wine individuals

:Chardonnay a :WhiteWine ;
    rdfs:label "Chardonnay" .

:SauvignonBlanc a :WhiteWine ;
    rdfs:label "Sauvignon Blanc" .

:PinotNoir a :RedWine ;
    rdfs:label "Pinot Noir" .

:CabernetSauvignon a :RedWine ;
    rdfs:label "Cabernet Sauvignon" .

# Bread individuals

:SourdoughBread a :Sourdough ;
    rdfs:label "Sourdough Bread" .

:BaguetteBread a :Baguette ;
    rdfs:label "Baguette Bread" .

:RyeLoaf a :RyeBread ;
    rdfs:label "Rye Bread" .

:WholeGrainLoaf a :WholeGrainBread ;
    rdfs:label "Whole Grain Bread" .

# Pairing relationship

:pairsWellWith a owl:ObjectProperty ;
    rdfs:domain :Bread ;
    rdfs:range :Wine ;
    rdfs:label "pairs well with" .

# Example pairing assertions

:SourdoughBread :pairsWellWith :Chardonnay .
:BaguetteBread :pairsWellWith :SauvignonBlanc .
:RyeLoaf :pairsWellWith :PinotNoir .
:WholeGrainLoaf :pairsWellWith :CabernetSauvignon .
"""


def create_turtle():

    path = ONTOLOGY_DIR / "travel_food_pairing_extension.ttl"

    path.write_text(
        TURTLE_CONTENT.strip() + "\n",
        encoding="utf-8"
    )

    print("Created project Turtle ontology:", path.name)


def download_file(url, filename):

    path = ONTOLOGY_DIR / filename

    if path.exists() and path.stat().st_size > 0:
        print("Already available:", filename)
        return True

    try:

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=30
        )

        response.raise_for_status()

        if not response.content:
            raise ValueError("Downloaded file is empty.")

        path.write_bytes(response.content)

        print("Downloaded:", filename)
        return True

    except Exception as error:

        print("Optional download unavailable:", filename)
        print("Reason:", error)

        return False


def main():

    print("\nAI TRAVEL PLANNER: KNOWLEDGE BASE SETUP")
    print("=" * 50)

    # FoodOn ontology
    download_file(
        "https://purl.obolibrary.org/obo/foodon.owl",
        "foodon.owl"
    )

    # W3C OWL Guide example files
    download_file(
        "https://www.w3.org/TR/2004/REC-owl-guide-20040210/wine.rdf",
        "wine.rdf"
    )

    download_file(
        "https://www.w3.org/TR/2004/REC-owl-guide-20040210/food.rdf",
        "food.rdf"
    )

    # Always generate the local Turtle ontology.
    create_turtle()

    print("\nSETUP COMPLETED")
    print("Ontology folder:", ONTOLOGY_DIR)


if __name__ == "__main__":
    main()
