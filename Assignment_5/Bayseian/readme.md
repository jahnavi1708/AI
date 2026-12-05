# Assignment 7: Bayesian Networks

## Medical Diagnosis using Bayesian Networks

### 1. Introduction

A Bayesian Network is a probabilistic graphical model that represents variables and their conditional dependencies using a directed acyclic graph (DAG).

It uses probability theory and Bayes' theorem to reason under uncertainty.

Bayesian Networks are useful in:
- Medical diagnosis
- Weather prediction
- Risk assessment
- Fault detection
- Decision support systems

### 2. Objective

The objectives of this assignment are:

1. To understand Bayesian Networks.
2. To explore tools used for Bayesian Network modelling.
3. To represent a problem using a probabilistic graphical model.
4. To define Conditional Probability Tables.
5. To perform inference using observed evidence.
6. To implement a practical example using Python.

### 3. Tools Explored

| Tool | Purpose |
|---|---|
| pgmpy | Creating Bayesian Networks and performing inference |
| GeNIe Modeler | Graphical Bayesian Network modelling |
| Netica | Probabilistic graphical modelling and inference |
| BayesiaLab | Bayesian Network analysis |
| Python | Implementation and experimentation |
| NetworkX | Visualizing network structure |

### 4. Problem Description

This project implements a hypothetical medical diagnosis model.

The objective is to estimate the probability of a disease based on:
- Fever
- Cough
- Diagnostic test result

The network contains four random variables:

- Disease
- Fever
- Cough
- TestPositive

### 5. Bayesian Network Structure

The model is represented as:

```text
          Disease
          /  |  \
         /   |   \
      Fever Cough TestPositive
```

Disease is the parent node, and the remaining variables depend on it.

### 6. Conditional Probability Tables

The model uses illustrative probabilities.

Prior probabilities:

```text
P(Disease = Yes) = 0.10
P(Disease = No)  = 0.90
```

Conditional probabilities:

| Variable | Probability |
|---|---:|
| Fever given Disease | 0.80 |
| Fever given No Disease | 0.10 |
| Cough given Disease | 0.70 |
| Cough given No Disease | 0.20 |
| Positive test given Disease | 0.95 |
| Positive test given No Disease | 0.10 |

These probabilities are demonstration values, not real clinical statistics.

### 7. Bayes' Theorem

Bayes' theorem is:

```text
P(A|B) = [P(B|A) × P(A)] / P(B)
```

Where:

- P(A|B) is the posterior probability.
- P(B|A) is the likelihood.
- P(A) is the prior probability.
- P(B) is the evidence probability.

Bayesian inference updates the probability of a hypothesis when new evidence becomes available.

### 8. Technologies Used

- Python
- Streamlit
- pgmpy
- NetworkX
- Matplotlib
- NumPy
- Pandas

### 9. Installation

Install Python 3.10 or 3.11.

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

### 10. Run the Application

From the project root directory:

```bash
streamlit run app.py
```

Open the following address in your browser:

http://localhost:8501

### 11. How to Use

1. Open the Introduction tab to understand Bayesian Networks.
2. Open Network Model to explore the graph and probability tables.
3. Open Diagnosis Inference.
4. Select whether fever is present.
5. Select whether cough is present.
6. Select the diagnostic test result.
7. Click Calculate Probability.
8. Observe the posterior probabilities of disease and no disease.

### 12. Inference

The application uses Variable Elimination from pgmpy.

Variable Elimination calculates the posterior distribution of a query variable based on the observed evidence.

The model estimates:

```text
P(Disease | Fever, Cough, TestPositive)
```

The result changes as the evidence changes.

### 13. Result

The project demonstrates the construction of a Bayesian Network, the representation of conditional dependencies, and probabilistic inference using observed evidence.

### 14. Limitations

- The probabilities are hypothetical and intended only for educational demonstration.
- The network is not validated for real-world medical diagnosis.
- The model assumes conditional independence of symptoms and test results given the disease.
- Only one hypothetical disease is represented.
- The model does not learn probabilities from a clinical dataset.

### 15. Future Enhancements

- Add multiple diseases and symptoms.
- Learn conditional probabilities from datasets.
- Introduce more complex Bayesian Network structures.
- Compare inference algorithms.
- Explore graphical modelling using GeNIe or Netica.

### 16. Conclusion

This assignment demonstrates probabilistic reasoning using Bayesian Networks. The project models dependencies between disease, symptoms, and diagnostic test results using a directed acyclic graph and Conditional Probability Tables. The pgmpy library performs inference to estimate posterior probabilities based on observed evidence.

The application illustrates how Bayesian Networks can support reasoning under uncertainty.
