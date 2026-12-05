
from pathlib import Path

import streamlit as st
import pandas as pd

from ontology_engine import (
    build_graph,
    pairing_recommendations,
    food_hierarchy,
    ontology_stats
)

from travel_agent import (
    get_indian_tourist_places,
    load_preference_dataset,
    estimate_trip_cost
)


# ==================================================
# PAGE CONFIGURATION
# ==================================================

ROOT = Path(__file__).resolve().parent

st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="🧭",
    layout="wide"
)


# ==================================================
# LOAD ONTOLOGY
# ==================================================

@st.cache_resource
def initialize_knowledge_graph():
    return build_graph()


try:
    graph = initialize_knowledge_graph()

except Exception as error:
    st.error("Could not initialize the local knowledge graph.")
    st.exception(error)
    st.stop()


# ==================================================
# HEADER
# ==================================================

st.title("🧭 AI-Based Travel Planner")

st.markdown(
    """
    An ontology-based travel planning application that
    combines existing knowledge bases, tourist information,
    food and wine relationships, personal preferences,
    and travel cost assessment.
    """
)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.header("Your Travel Preferences")

    days = st.number_input(
        "Number of days",
        min_value=1,
        max_value=30,
        value=3
    )

    people = st.number_input(
        "Number of travellers",
        min_value=1,
        max_value=20,
        value=2
    )

    interests = st.multiselect(
        "Your interests",
        [
            "History",
            "Culture",
            "Nature",
            "Adventure",
            "Food",
            "Architecture",
            "Beach"
        ],
        default=["History", "Culture"]
    )

    budget = st.number_input(
        "Total budget (₹)",
        min_value=1000,
        value=20000,
        step=1000
    )

    st.divider()

    st.subheader("Estimated Expenses")

    hotel = st.number_input(
        "Hotel per room per night (₹)",
        min_value=0,
        value=2500,
        step=250
    )

    food = st.number_input(
        "Food per person per day (₹)",
        min_value=0,
        value=700,
        step=100
    )

    transport = st.number_input(
        "Group transport per day (₹)",
        min_value=0,
        value=1000,
        step=100
    )

    tickets = st.number_input(
        "Attraction tickets per person (₹)",
        min_value=0,
        value=500,
        step=100
    )


# ==================================================
# TABS
# ==================================================

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "🌍 Travel Planner",
        "🍷 Food & Wine",
        "🧠 Knowledge Graph",
        "📊 Dataset"
    ]
)


# ==================================================
# TAB 1: TRAVEL PLANNER
# ==================================================

with tab1:

    st.header("Explore Indian Tourist Places")

    if st.button(
        "Find Tourist Places",
        type="primary"
    ):

        with st.spinner("Connecting to Wikidata..."):

            result = get_indian_tourist_places()

        if isinstance(result, tuple):

            st.error(result[1])

        elif result is None or result.empty:

            st.warning("No tourist places found.")

        else:

            st.session_state["tourist_places"] = result

            st.success(
                f"Retrieved {len(result)} tourist places."
            )

    places = st.session_state.get(
        "tourist_places",
        pd.DataFrame()
    )

    if not places.empty:

        st.subheader("Tourist Places")

        st.dataframe(
            places,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Tourist Places",
            data=places.to_csv(index=False),
            file_name="tourist_places.csv",
            mime="text/csv"
        )

        # ------------------------------------------
        # PREFERENCE MATCHING
        # ------------------------------------------

        st.divider()

        st.subheader("Interest-Based Recommendations")

        def score_place(row):

            searchable = (
                str(row.get("name", ""))
                + " "
                + str(row.get("description", ""))
            ).lower()

            return sum(
                1
                for interest in interests
                if interest.lower() in searchable
            )

        ranked = places.copy()

        ranked["Preference Score"] = ranked.apply(
            score_place,
            axis=1
        )

        ranked = ranked.sort_values(
            by="Preference Score",
            ascending=False
        )

        st.dataframe(
            ranked,
            use_container_width=True,
            hide_index=True
        )

        # ------------------------------------------
        # DAY-WISE ITINERARY
        # ------------------------------------------

        st.divider()

        st.subheader("Suggested Itinerary")

        selected = ranked.head(
            int(days) * 3
        ).to_dict("records")

        for day in range(1, int(days) + 1):

            start = (day - 1) * 3
            end = day * 3

            daily_places = selected[start:end]

            with st.expander(
                f"Day {day}",
                expanded=True
            ):

                if daily_places:

                    for place in daily_places:

                        st.write(
                            f"📍 **{place['name']}**"
                        )

                        description = place.get(
                            "description",
                            ""
                        )

                        if description:
                            st.caption(description)

                        uri = place.get("uri", "")

                        if uri:
                            st.markdown(
                                f"[View place on Wikidata]({uri})"
                            )

                else:

                    st.write("Free time for exploration.")

    else:

        st.info(
            "Press Find Tourist Places to retrieve "
            "destinations from Wikidata."
        )

    # ----------------------------------------------
    # COST ASSESSMENT
    # ----------------------------------------------

    st.divider()

    st.header("Trip Cost Assessment")

    costs = estimate_trip_cost(
        days=days,
        people=people,
        hotel=hotel,
        food=food,
        transport=transport,
        tickets=tickets
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Estimated Cost",
        f"₹{costs['Total']:,.0f}"
    )

    col2.metric(
        "Cost Per Person",
        f"₹{costs['Per person']:,.0f}"
    )

    col3.metric(
        "Your Budget",
        f"₹{budget:,.0f}"
    )

    breakdown = pd.DataFrame({
        "Expense": [
            "Hotel",
            "Food",
            "Transport",
            "Attraction Tickets"
        ],
        "Cost": [
            costs["Hotel"],
            costs["Food"],
            costs["Transport"],
            costs["Tickets"]
        ]
    })

    st.subheader("Expense Breakdown")

    st.dataframe(
        breakdown,
        use_container_width=True,
        hide_index=True
    )

    st.bar_chart(
        breakdown.set_index("Expense")
    )

    if costs["Total"] <= budget:
        st.success("Your estimated trip is within budget.")
    else:
        st.warning("Your estimated trip exceeds your budget.")

    st.caption(
        "Costs are estimates based on your inputs, "
        "not live supplier prices."
    )


# ==================================================
# TAB 2: FOOD AND WINE
# ==================================================

with tab2:

    st.header("Food and Wine Recommendations")

    st.write(
        "Find bread recommendations through ontology "
        "relationships and SPARQL queries."
    )

    wine = st.selectbox(
        "Select a wine",
        [
            "Chardonnay",
            "Sauvignon Blanc",
            "Pinot Noir",
            "Cabernet Sauvignon"
        ]
    )

    if st.button("Recommend Bread"):

        matches = pairing_recommendations(
            graph,
            wine
        )

        if matches:

            st.success(f"Bread pairing for {wine}")

            for bread in matches:
                st.write(f"🥖 {bread}")

        else:

            st.warning("No pairing found.")

    st.divider()

    st.subheader("Food Hierarchy")

    hierarchy = food_hierarchy(graph)

    if hierarchy:

        hierarchy_df = pd.DataFrame(
            hierarchy,
            columns=["Food Class", "Parent Class"]
        )

        st.dataframe(
            hierarchy_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No hierarchy records available.")

    st.caption(
        "Pairing assertions are examples defined in the "
        "project's own Turtle extension."
    )


# ==================================================
# TAB 3: KNOWLEDGE GRAPH
# ==================================================

with tab3:

    st.header("Knowledge Graph Statistics")

    stats = ontology_stats(graph)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "RDF Triples",
        stats["triples"]
    )

    col2.metric(
        "OWL Classes",
        stats["classes"]
    )

    col3.metric(
        "Object Properties",
        stats["object_properties"]
    )

    st.divider()

    st.subheader("Knowledge Sources")

    source_table = pd.DataFrame({
        "Knowledge Base": [
            "FoodOn",
            "W3C Wine Ontology",
            "W3C Food Ontology",
            "Wikidata",
            "Project Turtle Extension"
        ],
        "Purpose": [
            "Food concepts and hierarchy",
            "Wine concepts",
            "Food concepts",
            "Tourist places",
            "Bread classes and wine pairings"
        ]
    })

    st.dataframe(
        source_table,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# TAB 4: DATASET
# ==================================================

with tab4:

    st.header("Travel Preference Dataset")

    dataset_path = ROOT / "data" / "travel_preferences.csv"

    if dataset_path.exists():

        df, error = load_preference_dataset(dataset_path)

        if error:

            st.error(error)

        else:

            st.success("Dataset loaded successfully.")

            col1, col2 = st.columns(2)

            col1.metric("Records", len(df))
            col2.metric("Columns", len(df.columns))

            st.subheader("Dataset Preview")

            st.dataframe(
                df.head(20),
                use_container_width=True,
                hide_index=True
            )

            information = pd.DataFrame({
                "Column": df.columns,
                "Data Type": df.dtypes.astype(str).values,
                "Missing Values": df.isnull().sum().values
            })

            st.subheader("Dataset Information")

            st.dataframe(
                information,
                use_container_width=True,
                hide_index=True
            )

    else:

        st.info(
            "Optional travel preference dataset not found. "
            "Other application features remain available."
        )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "AI-Based Travel Planner | Python | Streamlit | RDFLib"
)
