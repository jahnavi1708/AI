
import streamlit as st
import matplotlib.pyplot as plt
import networkx as nx

from bayesian_model import (
    build_model,
    calculate_probability,
    get_network
)

st.set_page_config(
    page_title="Bayesian Medical Diagnosis",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 Medical Diagnosis using Bayesian Networks")

st.write(
    "Explore probabilistic reasoning using a Bayesian Network."
)

model = build_model()

tab1, tab2, tab3 = st.tabs([
    "Introduction",
    "Network Model",
    "Diagnosis Inference"
])

with tab1:

    st.header("What is a Bayesian Network?")

    st.write("""
    A Bayesian Network is a probabilistic graphical model
    representing random variables and their conditional
    dependencies using a directed acyclic graph (DAG).

    It combines:
    - Nodes representing random variables.
    - Directed edges representing dependencies.
    - Conditional Probability Tables (CPTs).
    - Bayesian inference to calculate probabilities.
    """)

    st.info(
        "Example: Estimate disease probability using "
        "fever, cough, and a diagnostic test result."
    )

    st.warning(
        "This is an educational probability demonstration, "
        "not a medical diagnostic tool."
    )

with tab2:

    st.header("Bayesian Network Structure")

    st.write("""
    The model contains four variables:

    - Disease: whether the hypothetical disease is present.
    - Fever: whether fever is observed.
    - Cough: whether cough is observed.
    - TestPositive: whether the test result is positive.
    """)

    network = get_network()

    fig, ax = plt.subplots(figsize=(10, 6))

    pos = {
        "Disease": (0, 1),
        "Fever": (-1, 0),
        "Cough": (0, 0),
        "TestPositive": (1, 0)
    }

    nx.draw_networkx(
        network,
        pos,
        ax=ax,
        with_labels=True,
        node_color="lightblue",
        node_size=3000,
        font_size=10,
        arrows=True
    )

    ax.axis("off")
    st.pyplot(fig)

    st.subheader("Model Structure")

    st.code("""
Disease → Fever
Disease → Cough
Disease → TestPositive
""")

    st.subheader("Conditional Probability Tables")

    st.write("Prior probability of disease:")
    st.code("""
P(Disease = Yes) = 0.10
P(Disease = No)  = 0.90
""")

    st.write("Conditional probabilities:")
    st.code("""
P(Fever = Yes | Disease = Yes) = 0.80
P(Fever = Yes | Disease = No)  = 0.10

P(Cough = Yes | Disease = Yes) = 0.70
P(Cough = Yes | Disease = No)  = 0.20

P(TestPositive = Yes | Disease = Yes) = 0.95
P(TestPositive = Yes | Disease = No)  = 0.10
""")

with tab3:

    st.header("Probabilistic Inference")

    st.write(
        "Choose observed evidence to calculate "
        "the posterior probability of disease."
    )

    fever = st.selectbox(
        "Fever",
        ["Not observed", "Yes", "No"]
    )

    cough = st.selectbox(
        "Cough",
        ["Not observed", "Yes", "No"]
    )

    test = st.selectbox(
        "Test result",
        ["Not observed", "Positive", "Negative"]
    )

    if st.button("Calculate Probability"):

        evidence = {}

        if fever != "Not observed":
            evidence["Fever"] = 0 if fever == "Yes" else 1

        if cough != "Not observed":
            evidence["Cough"] = 0 if cough == "Yes" else 1

        if test != "Not observed":
            evidence["TestPositive"] = (
                0 if test == "Positive" else 1
            )

        probabilities = calculate_probability(
            model,
            evidence
        )

        disease_probability = probabilities["Disease"] * 100
        no_disease_probability = probabilities["No Disease"] * 100

        st.subheader("Inference Results")

        col1, col2 = st.columns(2)

        col1.metric(
            "Probability of Disease",
            f"{disease_probability:.2f}%"
        )

        col2.metric(
            "Probability of No Disease",
            f"{no_disease_probability:.2f}%"
        )

        st.write("Posterior probability distribution")

        st.bar_chart({
            "Probability (%)": {
                "Disease": disease_probability,
                "No Disease": no_disease_probability
            }
        })

        st.caption(
            "The result is conditional on the selected evidence "
            "and the illustrative probabilities defined in the model."
        )
