
from rdflib import Namespace, RDF, RDFS, OWL, Literal

EX = Namespace("http://example.org/university/")

CLASSES = [
    EX.Person,
    EX.Student,
    EX.Professor,
    EX.Course,
    EX.Department,
    EX.ResearchProject,
    EX.Skill
]

PROPERTIES = {
    EX.enrolledIn: (EX.Student, EX.Course),
    EX.teaches: (EX.Professor, EX.Course),
    EX.belongsTo: (EX.Person, EX.Department),
    EX.guides: (EX.Professor, EX.Student),
    EX.worksOn: (EX.Person, EX.ResearchProject),
    EX.hasSkill: (EX.Person, EX.Skill),
    EX.prerequisite: (EX.Course, EX.Course)
}


def add_ontology(graph):

    # Create OWL classes
    for cls in CLASSES:
        graph.add((cls, RDF.type, OWL.Class))

    # Subclass relationships
    graph.add((EX.Student, RDFS.subClassOf, EX.Person))
    graph.add((EX.Professor, RDFS.subClassOf, EX.Person))

    # Object properties with domains and ranges
    for prop, (domain, range_) in PROPERTIES.items():
        graph.add((prop, RDF.type, OWL.ObjectProperty))
        graph.add((prop, RDFS.domain, domain))
        graph.add((prop, RDFS.range, range_))

    # Class labels
    labels = {
        EX.Person: "Person",
        EX.Student: "Student",
        EX.Professor: "Professor",
        EX.Course: "Course",
        EX.Department: "Department",
        EX.ResearchProject: "Research Project",
        EX.Skill: "Skill"
    }

    for entity, label in labels.items():
        graph.add((
            entity,
            RDFS.label,
            Literal(label)
        ))

    return graph
