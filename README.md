# Unemployment Analysis with Python

## Overview
This project analyzes the unemployment rate in India, focusing on the impact of the Covid-19 pandemic. It utilizes Python for data cleaning, exploratory data analysis (EDA), and visualization. A Flask-based web application provides an interactive dashboard to explore the insights.

## Dataset
The dataset used in this analysis is "Unemployment in India", which contains state-wise unemployment data including the estimated unemployment rate, employed count, and labour participation rate.
- **Source**: [Kaggle - Unemployment in India](https://www.kaggle.com/datasets/gokulrajkmv/unemployment-in-india)

## Features
- **Data Analysis**:
    - Cleaning and preprocessing of the raw dataset.
    - Exploratory Data Analysis (EDA) to understand distributions and trends.
    - Specific analysis of the Covid-19 impact (Pre-Covid vs. Covid periods).
- **Interactive Dashboard**:
    - Built with **Flask** (Backend) and **Chart.js** (Frontend).
    - Visualizes unemployment trends over time.
    - Compares state-wise unemployment rates.
    - Displays the distribution of unemployment rates.

## Tech Stack
- **Language**: Python
- **Libraries**: Pandas, Matplotlib, Seaborn, Flask
- **Frontend**: HTML, CSS, JavaScript (Chart.js)

## Project Structure
```
c:\Unemployment Analysis with Python\
│
├── analysis.py            # Script for data cleaning and generating static plots
├── app.py                 # Flask application entry point
├── requirements.txt       # Project dependencies
├── Unemployment in India.csv # Dataset
├── inspection_result.txt  # Data inspection logs
│
├── static/
│   ├── css/
│   │   └── style.css      # Dashboard styling
│   ├── js/
│   │   └── main.js        # Dashboard logic and charts
│   └── images/            # Generated static plots
│
└── templates/
    └── index.html         # Dashboard HTML template
```

## How to Run

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run Analysis (Optional)**:
    To regenerate the static analysis plots:
    ```bash
    python analysis.py
    ```

3.  **Start the Dashboard**:
    ```bash
    python app.py
    ```

4.  **Access the Application**:
    Open your web browser and navigate to `http://localhost:5000`.

## Insights
- The analysis highlights a significant shift in unemployment rates during the Covid-19 lockdown period (starting March 2020).
- State-wise comparisons reveal regional disparities in employment stability.
