# Telangana Map Colouring Using AC-3 Algorithm

## 📌 Project Overview

This project implements the **Map Colouring Problem** using the Artificial Intelligence constraint satisfaction technique, specifically the **AC-3 (Arc Consistency Algorithm)** combined with Backtracking Search.

The objective is to colour all 33 districts of Telangana such that no two neighbouring districts share the same colour.

## 🎯 Objectives

- Represent Telangana districts as a constraint satisfaction problem (CSP).
- Define neighbouring districts using a graph.
- Apply the AC-3 algorithm to maintain arc consistency.
- Use Backtracking Search to find a valid colour assignment.
- Ensure that adjacent districts have different colours.

## 🛠️ Technologies Used

- Python
- Google Colab / Jupyter Notebook
- Collections module (`deque`)

## 🧠 Algorithms Used

### 1. AC-3 Algorithm

AC-3 (Arc Consistency Algorithm 3) reduces the possible colour domains of districts by removing values that violate constraints.

### 2. Backtracking Search

Backtracking Search assigns colours to districts while checking whether the constraints are satisfied. It uses the Minimum Remaining Values (MRV) heuristic to select the next district.

### 3. Constraint Satisfaction Problem

The problem is represented using:

- **Variables:** 33 districts of Telangana.
- **Domains:** Red, Green, Blue, Yellow.
- **Constraints:** Neighbouring districts must have different colours.

## ⚙️ Project Implementation

The implementation follows these steps:

1. Define all 33 districts of Telangana.
2. Create a graph representing neighbouring districts.
3. Make the adjacency relationships symmetric.
4. Initialize four possible colours for every district.
5. Implement the `revise()` function to remove inconsistent values.
6. Apply AC-3 to enforce arc consistency.
7. Use Backtracking Search with MRV to assign colours.
8. Display the final colour assignment and validate the solution.

## 📂 Project Structure

```text
Assignment_4AC3/
│
├── ac3GraphAlgorithm.ipynb
└── README.md
```

## ▶️ How to Run

**Using Google Colab:**

1. Download or clone this repository.
2. Open Google Colab.
3. Upload `ac3GraphAlgorithm.ipynb`.
4. Run all cells.
5. View the final colour assignment and validation result.

**Using Jupyter Notebook:**

1. Install Python.
2. Open the project folder.
3. Launch Jupyter Notebook.
4. Open `ac3GraphAlgorithm.ipynb`.
5. Run all cells.

No external Python libraries are required.

## 📊 Expected Output

The program displays:

- Colour assigned to each district.
- Total number of districts.
- Number of colours used.
- Whether the colouring is valid.

Example:

```text
TELANGANA MAP COLOURING RESULT
--------------------------------------------------
Adilabad                      : Red
Bhadradri Kothagudem          : Green
Hanumakonda                   : Blue
Hyderabad                     : Red
...

Total districts: 33
Number of colours: 4
Valid colouring: True
```

*Note: The actual colour assignments may vary.*

## ✅ Conclusion

This project demonstrates how Artificial Intelligence techniques can solve real-world constraint satisfaction problems. By combining AC-3 with Backtracking Search and the MRV heuristic, the program finds a valid map colouring for the districts of Telangana while ensuring that adjacent districts receive different colours.