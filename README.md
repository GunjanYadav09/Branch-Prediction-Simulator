
# Branch Prediction Simulator

A Python-based interactive Branch Prediction Simulator developed using Streamlit for understanding branch prediction techniques in Computer Organization and Architecture (COA).

## Features

- Simulates three branch prediction methods:
  - Always Taken
  - Always Not Taken
  - 1-Bit Predictor
- Accepts custom branch sequences (T and N).
- Calculates correct and incorrect predictions.
- Calculates prediction accuracy and misprediction rate.
- Estimates CPU cycles using a configurable misprediction penalty.
- Displays visual comparisons of prediction accuracy and CPU cycles.
- Provides branch-by-branch prediction analysis.

## Technologies Used

- Python
- Streamlit
- HTML
- CSS

## Installation and Execution

1. Clone the repository:

   git clone YOUR_REPOSITORY_URL

2. Navigate to the project folder:

   cd Branch-Prediction-Simulator

3. Install dependencies:

   pip install -r requirements.txt

4. Run the application:

   streamlit run app.py

## Prediction Methods

### Always Taken
Always predicts that the branch will be Taken.

### Always Not Taken
Always predicts that the branch will be Not Taken.

### 1-Bit Predictor
Uses the previous actual branch outcome to predict the next branch. Its initial prediction is Not Taken.

## CPU Cycle Formula

CPU Cycles = Total Branches + (Incorrect Predictions × Misprediction Penalty)

Note: This project uses a simplified educational CPU cycle calculation.

## Author

Gunjan Yadav

B.Tech CSE


## Application Screenshots

### 1. Main Dashboard
![Main Dashboard](screenshots/branch-prediction-simulator.png)

### 2. Prediction Results
![Prediction Results](screenshots/prediction-results.png)

### 3. Detailed Analysis
![Detailed Analysis](screenshots/detailed-analysis.png)

### 4. Performance Comparison
![Performance Comparison](screenshots/performance-comparison.png)


## Live Demo

Try the Branch Prediction Simulator here:

[Launch Branch Prediction Simulator](https://branch-prediction-simulator.streamlit.app)
