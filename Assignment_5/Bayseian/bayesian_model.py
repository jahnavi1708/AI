
from pgmpy.models import BayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination
import networkx as nx


def build_model():

    model = BayesianNetwork([
        ("Disease", "Fever"),
        ("Disease", "Cough"),
        ("Disease", "TestPositive")
    ])

    # Prior probability of disease
    disease_cpd = TabularCPD(
        variable="Disease",
        variable_card=2,
        values=[
            [0.90],
            [0.10]
        ]
    )

    # Fever probability given disease
    fever_cpd = TabularCPD(
        variable="Fever",
        variable_card=2,
        values=[
            [0.80, 0.10],
            [0.20, 0.90]
        ],
        evidence=["Disease"],
        evidence_card=[2]
    )

    # Cough probability given disease
    cough_cpd = TabularCPD(
        variable="Cough",
        variable_card=2,
        values=[
            [0.70, 0.20],
            [0.30, 0.80]
        ],
        evidence=["Disease"],
        evidence_card=[2]
    )

    # Test result probability given disease
    test_cpd = TabularCPD(
        variable="TestPositive",
        variable_card=2,
        values=[
            [0.95, 0.10],
            [0.05, 0.90]
        ],
        evidence=["Disease"],
        evidence_card=[2]
    )

    model.add_cpds(
        disease_cpd,
        fever_cpd,
        cough_cpd,
        test_cpd
    )

    if not model.check_model():
        raise ValueError("Invalid Bayesian Network")

    return model


def calculate_probability(model, evidence):

    inference = VariableElimination(model)

    result = inference.query(
        variables=["Disease"],
        evidence=evidence,
        show_progress=False
    )

    return {
        "No Disease": float(result.values[0]),
        "Disease": float(result.values[1])
    }


def get_network():
    return nx.DiGraph([
        ("Disease", "Fever"),
        ("Disease", "Cough"),
        ("Disease", "TestPositive")
    ])
