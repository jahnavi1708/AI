
from pathlib import Path
import math
import requests
import pandas as pd


ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"

DATA_DIR.mkdir(exist_ok=True)


def get_indian_tourist_places():

    endpoint = "https://query.wikidata.org/sparql"

    query = """
    SELECT DISTINCT ?place ?placeLabel ?description
    WHERE {
        ?place wdt:P17 wd:Q668 .

        {
            ?place wdt:P31/wdt:P279* wd:Q570116 .
        }
        UNION
        {
            ?place wdt:P31/wdt:P279* wd:Q839954 .
        }

        OPTIONAL {
            ?place schema:description ?description .
            FILTER(LANG(?description) = "en")
        }

        SERVICE wikibase:label {
            bd:serviceParam wikibase:language "en" .
        }
    }
    LIMIT 100
    """

    headers = {
        "Accept": "application/sparql-results+json",
        "User-Agent": "AITravelPlanner/1.0 (academic project)"
    }

    try:

        response = requests.get(
            endpoint,
            params={"query": query},
            headers=headers,
            timeout=25
        )

        response.raise_for_status()

        bindings = response.json()["results"]["bindings"]

        rows = []

        for item in bindings:

            rows.append({
                "name": item.get(
                    "placeLabel", {}
                ).get("value", "Unknown"),

                "description": item.get(
                    "description", {}
                ).get("value", "No description available"),

                "uri": item.get(
                    "place", {}
                ).get("value", "")
            })

        df = pd.DataFrame(
            rows,
            columns=["name", "description", "uri"]
        )

        if not df.empty:
            df = df.drop_duplicates(
                subset=["uri"]
            ).reset_index(drop=True)

        return df

    except requests.exceptions.RequestException as error:
        return None, f"Wikidata connection error: {error}"

    except (ValueError, KeyError, TypeError) as error:
        return None, f"Invalid Wikidata response: {error}"


def load_preference_dataset(file_path=None):

    if file_path is None:
        file_path = DATA_DIR / "travel_preferences.csv"

    file_path = Path(file_path)

    if not file_path.is_file():
        return None, f"Dataset not found: {file_path}"

    try:

        df = pd.read_csv(file_path)

        if df.empty:
            return None, "The dataset is empty."

        return df, None

    except Exception as error:
        return None, f"Dataset error: {error}"


def estimate_trip_cost(
    days,
    people,
    hotel,
    food,
    transport,
    tickets
):

    days = max(1, int(days))
    people = max(1, int(people))

    hotel = max(0, float(hotel))
    food = max(0, float(food))
    transport = max(0, float(transport))
    tickets = max(0, float(tickets))

    rooms = math.ceil(people / 2)
    nights = max(0, days - 1)

    hotel_cost = rooms * nights * hotel
    food_cost = people * days * food
    transport_cost = days * transport
    ticket_cost = people * tickets

    total = (
        hotel_cost
        + food_cost
        + transport_cost
        + ticket_cost
    )

    return {
        "Hotel": hotel_cost,
        "Food": food_cost,
        "Transport": transport_cost,
        "Tickets": ticket_cost,
        "Total": total,
        "Per person": total / people
    }


if __name__ == "__main__":

    print("TESTING TRAVEL AGENT")

    print("\nCost estimate:")

    print(
        estimate_trip_cost(
            days=3,
            people=2,
            hotel=2500,
            food=700,
            transport=1000,
            tickets=500
        )
    )

    print("\nTesting optional preference dataset:")

    dataset, error = load_preference_dataset()

    if error:
        print(error)
    else:
        print(dataset.head())

    print("\nTravel agent test completed.")
