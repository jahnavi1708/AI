# AQI AI Intelligence Analyst 🌍

## Project Overview

The **AQI AI Intelligence Analyst** is a Python-based project that analyzes air-quality data and uses an AI-powered interface to answer questions about pollution levels.

It processes raw air-quality data, generates statistical summaries, and provides an interactive Streamlit application where users can explore city-wise pollution, monitoring-station information, and pollutant statistics.

## Features

- **Data preprocessing:** Cleans and transforms the raw air-quality dataset.
- **Data analysis:** Generates city-wise and station-wise summaries.
- **Pollutant statistics:** Calculates mean, median, minimum, maximum, and standard deviation for available pollutants.
- **AI-powered analysis:** Uses a Groq language model with a Pandas DataFrame agent to answer questions about the dataset.
- **Interactive interface:** Provides a Streamlit-based interface for exploring air-quality information.

## Technologies Used

- Python
- Pandas and NumPy
- Streamlit
- LangChain
- Groq LLM
- CSV datasets

## Project Structure

```text
AQI/
│
├── app.py
├── aqi_agent.py
├── Preprocessing.py
├── DataAnalysis.py
├── requirements.txt
│
├── Data/
│   ├── raw/
│   └── processed/
│
└── outputs/
    ├── city_summary.csv
    ├── station_summary.csv
    └── pollutant_statistics.csv
```

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd AQI
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API key

Set your API key as an environment variable. Do not hardcode it in Python files or upload it to GitHub.

### 5. Run preprocessing

```bash
python Preprocessing.py
```

### 6. Generate analysis outputs

```bash
python DataAnalysis.py
```

### 7. Launch the application

```bash
streamlit run app.py
```

## Dataset and Analysis

The project uses raw air-quality observations and generates processed data and statistical summaries for available pollutants, including:

- PM2.5
- PM10
- NO2
- SO2
- CO
- OZONE
- NH3

## Note on AQI Calculation

The current implementation creates a dataset-derived pollution index using the maximum available pollutant value in each record and categorizes observations using dataset percentiles.

This is a simplified analytical approach, not the official CPCB AQI calculation methodology.

## Future Improvements

- Integrate official AQI calculation methodology.
- Add live air-quality data from an API.
- Include location-based AQI lookup.
- Improve visualizations and pollution trend analysis.
- Add more detailed recommendations based on pollution levels.