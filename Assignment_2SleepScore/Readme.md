# Sleep Score Analyzer 🌙

## Project Overview

The **Sleep Score Analyzer** is a Python-based project that calculates an individual's sleep score using lifestyle-related factors such as sleep duration, sleep quality, stress level, physical activity, and sleep disorders.

The project includes a Jupyter Notebook for sleep-score analysis and a Streamlit application that allows users to enter their details and calculate their sleep score interactively.

## Features

- Calculates a sleep score out of 100.
- Evaluates sleep duration.
- Considers self-reported sleep quality.
- Includes stress level and physical activity.
- Accounts for the presence of sleep disorders.
- Displays the final score with a progress indicator.
- Provides feedback based on the calculated score.

## Technologies Used

- Python
- Pandas
- NumPy
- Jupyter Notebook
- Streamlit

## Project Structure

```text
Assignment_2SleepScore/
│
├── app.py
└── Assignment_2_Sleep_Score_Analysis.ipynb
```

## Sleep Score Calculation

The application uses a weighted scoring formula:

| Factor | Weight |
|---|---:|
| Sleep Duration | 30% |
| Sleep Quality | 25% |
| Stress Level | 20% |
| Physical Activity | 15% |
| Sleep Disorder | 10% |

The final score is calculated by combining the weighted scores of all five factors.

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Assignment_2SleepScore
```

### 3. Install Streamlit

```bash
pip install streamlit
```

### 4. Run the application

```bash
streamlit run app.py
```

## Score Interpretation

- **80–100:** Good sleep score.
- **60–79.99:** Moderate sleep score.
- **Below 60:** Areas for improvement.

## Notebook

`Assignment_2_Sleep_Score_Analysis.ipynb` contains the project's Jupyter Notebook analysis.

## Disclaimer

This project is intended for educational purposes. Its sleep score is based on a custom weighted formula and is not a medical assessment or a clinically validated sleep-quality measurement.