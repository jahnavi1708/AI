# AI-Based Travel Planner

An ontology-driven travel planning application developed using Python and Streamlit. The project combines knowledge representation, semantic web technologies, food and wine pairing, tourist-place discovery, personalized itinerary suggestions, and travel cost estimation.

## 1. Project Overview

The AI-Based Travel Planner is designed to help users explore tourist destinations, discover food and wine pairings, create simple travel itineraries, and estimate trip expenses.

The application uses RDF (Resource Description Framework) and OWL-based knowledge representation through RDFLib. It also connects to Wikidata to retrieve information about tourist places in India.

The project demonstrates how existing knowledge bases and semantic relationships can support intelligent travel recommendations.

## 2. Main Features

### 2.1 Travel Planning
- Explore tourist places in India.
- Retrieve destination information through Wikidata.
- Select interests such as history, culture, nature, adventure, food, architecture, and beaches.
- Generate a simple day-wise itinerary based on selected interests.

### 2.2 Food and Wine Pairing
- Uses an RDF knowledge graph to represent food and wine relationships.
- Organizes food items using a class hierarchy.
- Provides bread recommendations for selected wines.
- Demonstrates semantic relationships using RDF properties.

Example query:

**Which bread pairs well with Chardonnay?**

The application queries the knowledge graph and displays the matching bread recommendation.

### 2.3 Knowledge Representation
- Uses RDF and OWL concepts.
- Represents classes, subclasses, individuals, and properties.
- Loads ontology data using RDFLib.
- Supports SPARQL queries to retrieve information from the knowledge graph.

### 2.4 Personalized Travel Suggestions
- Takes user interests into account.
- Matches destination descriptions against selected interests.
- Organizes suggested destinations into a basic day-wise plan.

### 2.5 Travel Cost Estimation
Calculates an estimated trip budget based on:
- Number of travel days
- Number of people
- Hotel expenses
- Food expenses
- Transportation expenses
- Entry tickets

The application displays the total estimated cost and approximate cost per person.

### 2.6 Dataset Integration
The application can load an optional travel preference dataset from the `data` folder and display its contents.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| RDFLib | RDF knowledge graph management |
| RDF / OWL | Knowledge representation |
| SPARQL | Semantic queries |
| Pandas | Dataset handling |
| Requests | Retrieving external data |
| Wikidata | Tourist-place information |

## 4. Project Structure

```text
AItravelPlanner/
│
├── app.py
├── ontology_engine.py
├── travel_agent.py
├── download_knowledge.py
├── requirements.txt
├── README.md
│
├── ontologies/
│   └── travel_food_pairing_extension.ttl
│
├── data/
│   └── travel_preferences.csv
│
└── venv/
```

**File descriptions:**

- `app.py`: Main Streamlit application. Handles the interface, user inputs, travel planning, food and wine recommendations, and cost estimation.
- `ontology_engine.py`: Loads the RDF knowledge graph, retrieves ontology information, and executes semantic queries.
- `travel_agent.py`: Handles tourist-place retrieval, travel preference dataset loading, and trip cost calculations.
- `download_knowledge.py`: Prepares the ontology and attempts to retrieve external knowledge-base files.
- `requirements.txt`: Contains the Python libraries required to run the project.
- `ontologies/`: Stores ontology files used by the application.
- `data/`: Stores optional travel preference datasets.

## 5. Installation and Setup

### Step 1: Install Python

Install Python 3.10 or later.

Check the installation:

```bash
python --version
```

### Step 2: Open the project

Open the `AItravelPlanner` folder in Visual Studio Code.

Open the integrated terminal:

**Terminal → New Terminal**

Make sure the terminal is inside the project root directory, where `app.py` and `requirements.txt` are located.

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 6. Generate and Prepare the Knowledge Base

Before starting the application, run:

```bash
python download_knowledge.py
```

This script:
- Creates the required project folders.
- Attempts to download the configured external ontology resources.
- Generates the local food and wine pairing Turtle file.
- Stores the generated ontology in the `ontologies` folder.

The local food and wine pairing ontology is required for the pairing demonstration. External downloads may require an internet connection.

## 7. Run the Application

First, optionally test the ontology engine:

```bash
python ontology_engine.py
```

Then start the Streamlit application:

```bash
streamlit run app.py
```

## 8. How to Access the Application

After running the Streamlit command, the terminal will display a local URL.

Open your browser and visit:

**http://localhost:8501**

The application will open in your browser.

Keep the VS Code terminal running while using the application. To stop the application, press:

```text
Ctrl + C
```

## 9. How to Use the Application

### Tab 1: Travel Planner

1. Select the number of travel days.
2. Enter the number of people travelling.
3. Select your interests.
4. Enter estimated hotel, food, transport, and ticket costs.
5. Click the button to retrieve tourist destinations.
6. Explore the suggested destinations and generated itinerary.
7. Review the estimated trip budget.

### Tab 2: Food and Wine

1. Open the Food & Wine section.
2. Select a wine from the available list.
3. View the bread recommendations retrieved from the knowledge graph.
4. Explore the food class hierarchy.

### Tab 3: Knowledge Graph

1. Open the Knowledge Graph section.
2. View the ontology statistics.
3. Examine the number of RDF triples, classes, and object properties.
4. Review the knowledge-base information.

### Tab 4: Dataset

1. Open the Dataset section.
2. The application checks for the optional travel preference dataset.
3. If the CSV file exists, its contents and column information are displayed.

## 10. Knowledge Representation

The project uses RDF triples to represent relationships between entities.

An RDF triple follows this structure:

**Subject → Predicate → Object**

For example:

```text
SourdoughBread → pairsWellWith → Chardonnay
```

The ontology also represents:
- Bread as a class.
- Wine as a class.
- Specific bread varieties as individuals.
- Specific wines as individuals.
- Subclass relationships between food categories.
- Pairing relationships through an RDF property.

The knowledge graph is queried using SPARQL to retrieve relevant recommendations.

## 11. Running the Project Again

Whenever you reopen the project:

1. Open the project folder in VS Code.
2. Open a terminal.
3. Activate the virtual environment.
4. Run the application.

```bash
venv\Scripts\activate
streamlit run app.py
```

You only need to rerun `download_knowledge.py` if the ontology files have been removed or need to be regenerated.

## 12. Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError` | Activate the virtual environment and install requirements again. |
| Ontology file not found | Run `python download_knowledge.py`. |
| RDFLib parsing error | Check the ontology file and its RDF format. |
| Wikidata connection error | Check your internet connection and try again later. |
| Streamlit command not found | Run `python -m pip install streamlit`. |
| Port 8501 already in use | Run `streamlit run app.py --server.port 8502`. |
| Dataset not found | Check that the CSV file is inside the `data` folder. |

## 13. Limitations

- Tourist-place retrieval depends on the availability of the Wikidata SPARQL service.
- External ontology downloads require internet access.
- Food and wine pairing examples in the local extension are illustrative knowledge assertions.
- Travel recommendations use basic text matching rather than a trained machine-learning model.
- The itinerary is a simple recommendation and does not perform geographical route optimization.
- Cost estimates depend on the values entered by the user and are not live market prices.

## 14. Future Enhancements

- Integrate additional food, wine, and tourism ontologies.
- Add more detailed semantic relationships between tourist destinations.
- Introduce machine-learning-based personalized recommendations.
- Add map-based destination visualization.
- Include route optimization and distance calculations.
- Integrate live hotel and transportation prices.

## 15. Conclusion

The AI-Based Travel Planner demonstrates the application of knowledge representation and semantic web technologies in a practical travel-planning scenario. By combining RDF, OWL, SPARQL, external knowledge sources, and a Streamlit interface, the project provides a foundation for intelligent travel recommendations, food and wine pairing, itinerary generation, and travel cost estimation.

---

**Project:** AI-Based Travel Planner  
**Assignment:** 5  
**Primary Language:** Python  
**Interface:** Streamlit  
**Knowledge Representation:** RDF, OWL, SPARQL  
