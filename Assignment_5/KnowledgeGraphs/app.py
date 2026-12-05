
import streamlit as st
import pandas as pd

from knowledge_graph import build_knowledge_graph
from queries import (
    get_all_triples,
    search_entities,
    get_relationships,
    courses_for_student,
    students_for_course,
    professors_and_courses,
    get_statistics,
    get_label
)
from visualization import make_network, draw_network
from rdflib import RDFS, RDF, OWL


st.set_page_config(
    page_title="University Knowledge Graph",
    page_icon="🕸️",
    layout="wide"
)

@st.cache_resource
def load_graph():
    return build_knowledge_graph()


graph = load_graph()

st.title("🕸️ University Knowledge Graph Explorer")

st.caption(
    "Explore semantic relationships, ontology classes, "
    "SPARQL queries, and knowledge graph visualizations."
)

stats = get_statistics(graph)

c1, c2, c3, c4 = st.columns(4)

c1.metric("RDF Triples", stats["Triples"])
c2.metric("Entities", stats["Entities"])
c3.metric("OWL Classes", stats["Classes"])
c4.metric("Object Properties", stats["Object Properties"])

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Overview",
    "Graph Visualization",
    "Entity Search",
    "SPARQL Explorer",
    "Ontology",
    "Data Explorer"
])

with tab1:
    st.header("Knowledge Graph Overview")

    st.markdown("""
    A Knowledge Graph represents real-world entities and
    their relationships in a structured form.

    The project models a university domain containing:

    - Students
    - Professors
    - Courses
    - Departments
    - Research projects
    - Skills

    RDF represents each fact as a triple:

    **Subject → Predicate → Object**

    Example:

    `Alice → enrolledIn → Artificial Intelligence`
    """)

    st.subheader("Knowledge Base Summary")

    st.write({
        "Students": 20,
        "Professors": 8,
        "Courses": 12,
        "Departments": 5,
        "Research Projects": 6,
        "Skills": 8
    })

    st.info(
        "The graph is generated programmatically and saved "
        "as a Turtle RDF file in the data folder."
    )


with tab2:
    st.header("Knowledge Graph Visualization")

    entity_options = sorted(
        set(graph.subjects(RDFS.label, None)),
        key=lambda x: get_label(graph, x)
    )

    focus_mode = st.radio(
        "Visualization mode",
        ["Entire graph sample", "Explore one entity"],
        horizontal=True
    )

    if focus_mode == "Explore one entity":
        selected = st.selectbox(
            "Choose an entity",
            entity_options,
            format_func=lambda x: get_label(graph, x)
        )
        network = make_network(graph, focus_entity=selected)
    else:
        limit = st.slider(
            "Maximum relationships to display",
            20, 200, 100
        )
        network = make_network(graph, limit=limit)

    st.pyplot(draw_network(network), clear_figure=True)

    st.caption(
        "For a large knowledge graph, explore one entity at a time "
        "to make the relationships easier to read."
    )


with tab3:
    st.header("Entity Search")

    keyword = st.text_input(
        "Search students, professors, courses, departments, projects or skills"
    )

    if keyword:
        matches = search_entities(graph, keyword)

        if matches:
            selected_entity = st.selectbox(
                "Matching entities",
                matches,
                format_func=lambda x: get_label(graph, x)
            )

            st.subheader("Entity Relationships")

            relations = get_relationships(
                graph,
                str(selected_entity).split("/")[-1]
            )

            if relations:
                st.dataframe(
                    pd.DataFrame(relations),
                    use_container_width=True
                )

            else:
                st.info("No relationships found.")

        else:
            st.warning("No matching entity found.")


with tab4:
    st.header("SPARQL Query Explorer")

    query_type = st.selectbox(
        "Select a query",
        [
            "Courses enrolled by a student",
            "Students enrolled in a course",
            "Professors and their courses"
        ]
    )

    if query_type == "Courses enrolled by a student":

        names = [
            get_label(s)
            for s in graph.subjects(RDF.type, OWL.Nothing)
        ]

        names = [
            str(label)
            for entity, label in graph.subject_objects(RDFS.label)
            if (entity, RDF.type, __import__(
                "ontology"
            ).EX.Student) in graph
        ]

        student = st.selectbox(
            "Select student",
            sorted(names)
        )

        if st.button("Execute SPARQL"):
            results = courses_for_student(graph, student)
            st.write("Query results")
            st.dataframe(
                pd.DataFrame({"Courses": results}),
                use_container_width=True
            )

    elif query_type == "Students enrolled in a course":

        from ontology import EX

        course_names = [
            str(label)
            for entity, label in graph.subject_objects(RDFS.label)
            if (entity, RDF.type, EX.Course) in graph
        ]

        course = st.selectbox(
            "Select course",
            sorted(course_names)
        )

        if st.button("Execute SPARQL"):
            results = students_for_course(graph, course)
            st.dataframe(
                pd.DataFrame({"Students": results}),
                use_container_width=True
            )

    else:
        if st.button("Execute SPARQL"):
            results = professors_and_courses(graph)
            st.dataframe(
                pd.DataFrame(results),
                use_container_width=True
            )


with tab5:
    st.header("Ontology Explorer")

    st.subheader("OWL Classes")

    classes = sorted(
        set(graph.subjects(RDF.type, OWL.Class)),
        key=lambda x: get_label(graph, x)
    )

    for cls in classes:
        st.write("•", get_label(graph, cls))

    st.subheader("Subclass Relationships")

    subclass_rows = []

    for child, parent in graph.subject_objects(RDFS.subClassOf):
        subclass_rows.append({
            "Subclass": get_label(graph, child),
            "Parent Class": get_label(graph, parent)
        })

    st.dataframe(
        pd.DataFrame(subclass_rows),
        use_container_width=True
    )

    st.subheader("Object Properties")

    property_rows = []

    for prop in graph.subjects(RDF.type, OWL.ObjectProperty):
        property_rows.append({
            "Property": str(prop).split("/")[-1],
            "Domain": get_label(graph, graph.value(prop, RDFS.domain)),
            "Range": get_label(graph, graph.value(prop, RDFS.range))
        })

    st.dataframe(
        pd.DataFrame(property_rows),
        use_container_width=True
    )


with tab6:
    st.header("RDF Triple Explorer")

    triples = get_all_triples(graph)
    df = pd.DataFrame(triples)

    st.write(f"Total displayed triples: {len(df)}")

    relationship_filter = st.selectbox(
        "Filter by relationship",
        ["All"] + sorted(df["Relationship"].unique().tolist())
    )

    if relationship_filter != "All":
        df = df[
            df["Relationship"] == relationship_filter
        ]

    st.dataframe(
        df,
        use_container_width=True,
        height=450
    )

    st.download_button(
        "Download triples as CSV",
        df.to_csv(index=False),
        "university_triples.csv",
        "text/csv"
    )

    st.download_button(
        "Download knowledge graph as Turtle",
        graph.serialize(format="turtle"),
        "university_knowledge.ttl",
        "text/turtle"
    )
