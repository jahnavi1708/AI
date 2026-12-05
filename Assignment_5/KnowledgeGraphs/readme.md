# Assignment 6: Knowledge Graphs

## University Knowledge Graph Explorer

### 1. Introduction

A Knowledge Graph is a structured representation of information in which real-world entities are connected through meaningful relationships.

It represents knowledge using nodes and edges:
- Nodes represent entities.
- Edges represent relationships.
- Properties describe entities and relationships.

Knowledge Graphs help computers understand how different pieces of information are connected.

### 2. Objective

The objectives of this assignment are:

1. To understand the concept of Knowledge Graphs.
2. To explore tools used for building Knowledge Graphs.
3. To represent information using RDF triples.
4. To perform queries using SPARQL.
5. To visualize relationships between entities.

### 3. Tools Explored

| Tool | Purpose |
|---|---|
| RDFLib | Creating and querying RDF graphs using Python |
| Protégé | Designing and editing OWL ontologies |
| Apache Jena | Building semantic web applications |
| Neo4j | Managing property graph databases |
| NetworkX | Graph creation and visualization |
| SPARQL | Querying RDF knowledge graphs |

### 4. Implementation

This project implements a University Knowledge Graph.

It represents:
- Students
- Courses
- Professors
- Departments

Example relationships:

```text
Alice → enrolledIn → Artificial Intelligence
Alice → enrolledIn → Machine Learning
Dr. Smith → teaches → Artificial Intelligence
Bob → enrolledIn → Artificial Intelligence
```

The application uses RDFLib to construct the graph, SPARQL to retrieve information, and NetworkX to visualize relationships.

### 5. Technologies

- Python
- Streamlit
- RDFLib
- NetworkX
- Matplotlib
- Pandas
- RDF and SPARQL

### 6. Installation

Install Python 3.10 or later.

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 7. Run the Application

From the project root folder:

```bash
streamlit run app.py
```

Open the browser at:

http://localhost:8501

### 8. Application Modules

**Overview:** Displays graph statistics and explains Knowledge Graph concepts.

**Knowledge Graph:** Displays a visual representation of entities and relationships.

**SPARQL Query:** Retrieves courses associated with a selected student.

**Triples:** Displays the RDF triples and allows CSV export.

### 9. Result

The application successfully demonstrates how a Knowledge Graph can represent entities and relationships, how SPARQL retrieves information, and how graph visualization helps understand connected data.

### 10. Conclusion

This assignment demonstrates the construction and exploration of a Knowledge Graph using Python-based semantic web tools. RDFLib is used for knowledge representation, SPARQL for querying, and NetworkX for visualization. The project illustrates how structured relationships can make information easier to retrieve and understand.
