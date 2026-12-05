
import networkx as nx
import matplotlib.pyplot as plt
from rdflib import RDFS


def make_network(graph, focus_entity=None, limit=100):
    network = nx.DiGraph()

    labels = {
        subject: str(label)
        for subject, label in graph.subject_objects(RDFS.label)
    }

    triples = []

    if focus_entity:
        for predicate, obj in graph.predicate_objects(focus_entity):
            if predicate != RDFS.label:
                triples.append((focus_entity, predicate, obj))

        for subject, predicate in graph.subject_predicates(focus_entity):
            if predicate != RDFS.label:
                triples.append((subject, predicate, focus_entity))
    else:
        for subject, predicate, obj in graph:
            if predicate != RDFS.label:
                triples.append((subject, predicate, obj))

    for subject, predicate, obj in triples[:limit]:
        source = labels.get(subject, str(subject).split("/")[-1])
        target = labels.get(obj, str(obj).split("/")[-1])

        relation = str(predicate).split("/")[-1]

        network.add_edge(
            source,
            target,
            label=relation
        )

    return network


def draw_network(network):
    fig, ax = plt.subplots(figsize=(13, 8))

    if len(network.nodes) == 0:
        ax.text(0.5, 0.5, "No relationships to display",
                ha="center", va="center")
        ax.axis("off")
        return fig

    pos = nx.spring_layout(network, seed=42, k=1.2)

    nx.draw_networkx(
        network,
        pos,
        ax=ax,
        with_labels=True,
        node_color="skyblue",
        node_size=1800,
        font_size=8,
        arrows=True,
        edge_color="gray"
    )

    edge_labels = nx.get_edge_attributes(network, "label")

    nx.draw_networkx_edge_labels(
        network,
        pos,
        edge_labels=edge_labels,
        ax=ax,
        font_size=7
    )

    ax.axis("off")
    fig.tight_layout()

    return fig
