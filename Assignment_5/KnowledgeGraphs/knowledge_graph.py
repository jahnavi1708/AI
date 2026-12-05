
from pathlib import Path
from rdflib import Graph, Namespace, Literal, RDF, RDFS, XSD
from ontology import add_ontology, EX

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_FILE = DATA_DIR / "university_knowledge.ttl"


def add_entity(graph, name, entity_type, label, **attributes):
    entity = EX[name]

    graph.add((entity, RDF.type, entity_type))
    graph.add((entity, RDFS.label, Literal(label)))

    for key, value in attributes.items():
        graph.add((
            entity,
            EX[key],
            Literal(value)
        ))

    return entity


def build_knowledge_graph():

    DATA_DIR.mkdir(exist_ok=True)

    graph = Graph()
    graph.bind("ex", EX)
    graph.bind("rdf", RDF)
    graph.bind("rdfs", RDFS)

    add_ontology(graph)

    departments = [
        "Computer Science",
        "Electronics",
        "Mechanical Engineering",
        "Mathematics",
        "Information Technology"
    ]

    dept_entities = {}

    for dept in departments:
        key = dept.replace(" ", "")
        dept_entities[dept] = add_entity(
            graph, key, EX.Department, dept
        )

    course_data = [
        ("AI", "Artificial Intelligence", "CS", 4),
        ("ML", "Machine Learning", "CS", 4),
        ("DS", "Data Science", "CS", 3),
        ("DBMS", "Database Management", "CS", 4),
        ("CN", "Computer Networks", "CS", 3),
        ("OS", "Operating Systems", "CS", 4),
        ("SE", "Software Engineering", "IT", 3),
        ("Python", "Python Programming", "IT", 3),
        ("Robotics", "Robotics", "ME", 4),
        ("Signals", "Signal Processing", "EC", 3),
        ("Statistics", "Applied Statistics", "Math", 3),
        ("LinearAlgebra", "Linear Algebra", "Math", 3)
    ]

    courses = {}

    dept_lookup = {
        "CS": "Computer Science",
        "IT": "Information Technology",
        "ME": "Mechanical Engineering",
        "EC": "Electronics",
        "Math": "Mathematics"
    }

    for code, name, dept, credits in course_data:
        courses[code] = add_entity(
            graph,
            code,
            EX.Course,
            name,
            code=code,
            credits=credits
        )

        graph.add((
            courses[code],
            EX.belongsTo,
            dept_entities[dept_lookup[dept]]
        ))

    professors = []

    professor_names = [
        "Dr. Smith", "Dr. Johnson", "Dr. Williams",
        "Dr. Brown", "Dr. Davis", "Dr. Miller",
        "Dr. Wilson", "Dr. Taylor"
    ]

    professor_departments = [
        "Computer Science", "Computer Science",
        "Information Technology", "Electronics",
        "Mechanical Engineering", "Mathematics",
        "Computer Science", "Information Technology"
    ]

    for i, name in enumerate(professor_names):
        professor = add_entity(
            graph,
            f"Professor{i+1}",
            EX.Professor,
            name,
            designation="Professor"
        )

        graph.add((
            professor,
            EX.belongsTo,
            dept_entities[professor_departments[i]]
        ))

        professors.append(professor)

    students = []

    student_names = [
        "Alice", "Bob", "Charlie", "Diana", "Ethan",
        "Fiona", "George", "Hannah", "Ian", "Julia",
        "Kevin", "Laura", "Michael", "Nina", "Oliver",
        "Priya", "Quinn", "Rahul", "Sara", "Thomas"
    ]

    student_departments = [
        departments[i % len(departments)]
        for i in range(len(student_names))
    ]

    for i, name in enumerate(student_names):
        student = add_entity(
            graph,
            f"Student{i+1}",
            EX.Student,
            name,
            year=(i % 4) + 1
        )

        graph.add((
            student,
            EX.belongsTo,
            dept_entities[student_departments[i]]
        ))

        students.append(student)

    # Course instructors
    course_codes = list(courses.keys())

    for i, code in enumerate(course_codes):
        graph.add((
            professors[i % len(professors)],
            EX.teaches,
            courses[code]
        ))

    # Student course registrations
    for i, student in enumerate(students):
        first = course_codes[i % len(course_codes)]
        second = course_codes[(i + 3) % len(course_codes)]
        third = course_codes[(i + 6) % len(course_codes)]

        for code in {first, second, third}:
            graph.add((
                student,
                EX.enrolledIn,
                courses[code]
            ))

        graph.add((
            professors[i % len(professors)],
            EX.guides,
            student
        ))

    # Research projects
    projects = [
        "AI Research",
        "Smart Healthcare",
        "Autonomous Vehicles",
        "Data Analytics",
        "Renewable Energy",
        "Cybersecurity"
    ]

    project_entities = []

    for i, project in enumerate(projects):
        project_entity = add_entity(
            graph,
            f"Project{i+1}",
            EX.ResearchProject,
            project
        )
        project_entities.append(project_entity)

    for i, student in enumerate(students):
        graph.add((
            student,
            EX.worksOn,
            project_entities[i % len(project_entities)]
        ))

    # Skills
    skills = [
        "Python", "Machine Learning", "SQL",
        "Data Analysis", "Java", "Robotics",
        "Statistics", "Cloud Computing"
    ]

    skill_entities = []

    for i, skill in enumerate(skills):
        skill_entity = add_entity(
            graph,
            f"Skill{i+1}",
            EX.Skill,
            skill
        )
        skill_entities.append(skill_entity)

    for i, student in enumerate(students):
        graph.add((
            student,
            EX.hasSkill,
            skill_entities[i % len(skill_entities)]
        ))

        graph.add((
            student,
            EX.hasSkill,
            skill_entities[(i + 3) % len(skill_entities)]
        ))

    # Course prerequisites
    prerequisites = [
        ("AI", "Python"),
        ("ML", "Statistics"),
        ("DS", "Statistics"),
        ("Robotics", "AI"),
        ("Signals", "LinearAlgebra"),
        ("ML", "LinearAlgebra")
    ]

    for course, prerequisite in prerequisites:
        graph.add((
            courses[course],
            EX.prerequisite,
            courses[prerequisite]
        ))

    graph.serialize(
        destination=str(OUTPUT_FILE),
        format="turtle"
    )

    return graph


if __name__ == "__main__":
    g = build_knowledge_graph()
    print("Knowledge graph generated successfully.")
    print("Total triples:", len(g))
    print("Saved to:", OUTPUT_FILE)
