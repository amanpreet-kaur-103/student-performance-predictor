# AI-Powered Student Performance Predictor
A machine learning project that predicts student exam scores
and provides personalized study advice based on individual habits.

## Tech Stack
- Python, Pandas, NumPy
- Matplotlib, Seaborn
- Scikit-learn (Linear Regression)

## Features
- Exploratory Data Analysis with visualizations
- Data cleaning and preprocessing
- ML model trained on 10,000 student records
- 80/20 train-test split
- AI Study Advisor with personalized suggestions

## Results
- R² Score: 0.99
- Mean Squared Error: 4.18

## Project Structure
- `load_data.py` — Load and inspect the dataset
- `clean_data.py` — Handle missing values and save cleaned data
- `eda.py` — Exploratory Data Analysis with charts
- `train_model.py` — Train and evaluate the ML model
- `advisor.py` — AI Study Advisor (interactive predictions)

## How to Run
1. Clone this repo
2. Install dependencies: `pip install pandas numpy matplotlib seaborn scikit-learn`
3. Run `python clean_data.py`
4. Run `python train_model.py`
5. Run `python advisor.py` and enter your details