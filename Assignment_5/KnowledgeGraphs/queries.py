
from rdflib import Namespace, Literal
from ontology import EX


def get_label(graph, entity):
    label = graph.value(entity, EX.label)
    if label is None:
        from rdflib import RDFS
        label = graph.value(entity, RDFS.label)

    return str(label) if label else str(entity).split("/")[-1]


def get_all_triples(graph):
    from rdflib import RDFS

    rows = []

    for subject, predicate, obj in graph:
        if predicate == RDFS.label:
            continue

        rows.append({
            "Subject": get_label(graph, subject),
            "Relationship": str(predicate).split("/")[-1],
            "Object": get_label(graph, obj)
        })

    return rows


def search_entities(graph, keyword):
    from rdflib import RDFS

    keyword = keyword.lower().strip()
    results = set()

    for subject, label in graph.subject_objects(RDFS.label):
        if keyword in str(label).lower():
            results.add(subject)

    return sorted(
        results,
        key=lambda entity: get_label(graph, entity)
    )


def get_relationships(graph, entity_uri):
    from rdflib import RDFS

    entity = EX[entity_uri]

    rows = []

    for predicate, obj in graph.predicate_objects(entity):
        if predicate == RDFS.label:
            continue

        rows.append({
            "Direction": "Outgoing",
            "Relationship": str(predicate).split("/")[-1],
            "Entity": get_label(graph, obj)
        })

    for subject, predicate in graph.subject_predicates(entity):
        if predicate == RDFS.label:
            continue

        rows.append({
            "Direction": "Incoming",
            "Relationship": str(predicate).split("/")[-1],
            "Entity": get_label(graph, subject)
        })

    return rows


def courses_for_student(graph, student_name):
    query = """
    PREFIX ex: <http://example.org/university/>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

    SELECT DISTINCT ?courseName
    WHERE {
        ?student a ex:Student ;
                 rdfs:label ?studentName ;
                 ex:enrolledIn ?course .

        ?course rdfs:label ?courseName .

        FILTER(LCASE(STR(?studentName)) = LCASE(STR(?name)))
    }
    ORDER BY ?courseName
    """

    results = graph.query(
        query,
        initBindings={"name": Literal(student_name)}
    )

    return [str(row.courseName) for row in results]


def students_for_course(graph, course_name):
    query = """
    PREFIX ex: <http://example.org/university/>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

    SELECT DISTINCT ?studentName
    WHERE {
        ?student a ex:Student ;
                 rdfs:label ?studentName ;
                 ex:enrolledIn ?course .

        ?course rdfs:label ?courseName .

        FILTER(LCASE(STR(?courseName)) = LCASE(STR(?name)))
    }
    ORDER BY ?studentName
    """

    results = graph.query(
        query,
        initBindings={"name": Literal(course_name)}
    )

    return [str(row.studentName) for row in results]


def professors_and_courses(graph):
    query = """
    PREFIX ex: <http://example.org/university/>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

    SELECT ?professorName ?courseName
    WHERE {
        ?professor a ex:Professor ;
                   rdfs:label ?professorName ;
                   ex:teaches ?course .

        ?course rdfs:label ?courseName .
    }
    ORDER BY ?professorName
    """

    return [
        {
            "Professor": str(row.professorName),
            "Course": str(row.courseName)
        }
        for row in graph.query(query)
    ]


def get_statistics(graph):
    from rdflib import RDF, RDFS, OWL

    return {
        "Triples": len(graph),
        "Entities": len(set(graph.subjects(RDFS.label, None))),
        "Classes": len(set(graph.subjects(RDF.type, OWL.Class))),
        "Object Properties": len(
            set(graph.subjects(RDF.type, OWL.ObjectProperty))
        )
    }
