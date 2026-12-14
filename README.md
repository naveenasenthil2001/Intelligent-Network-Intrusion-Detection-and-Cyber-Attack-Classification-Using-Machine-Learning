## Intelligent Network Intrusion Detection and Cyber Attack Classification Using Machine Learning


Cyberattacks such as DoS, DDoS, Port Scanning, Brute Force, Web Attacks, and Bot activities pose significant threats to modern organizations. Traditional rule-based security systems often struggle to identify evolving attack patterns in large-scale network traffic.

This project develops an Intelligent Network Intrusion Detection System (NIDS) using Machine Learning techniques to automatically identify malicious network traffic and classify different types of cyberattacks. The solution performs data preprocessing, exploratory data analysis, feature engineering, model training, evaluation, and explainability analysis using SHAP and LIME.

The project is built using the CICIDS2017 Dataset and provides an end-to-end machine learning pipeline capable of detecting and classifying network intrusions with high accuracy.

## Objectives
Analyze network traffic data.
Detect malicious activities in network traffic.
Classify different cyberattack categories.
Perform feature selection and feature importance analysis.
Compare multiple machine learning algorithms.
Build an explainable AI-based intrusion detection system.
Deploy the final model using Streamlit.

## Technologies Used
Programming Language
Python
Libraries
NumPy
Pandas
Matplotlib
Seaborn
Scikit-Learn
XGBoost
SHAP
LIME
Joblib
Streamlit

## Dataset Information
Dataset

CICIDS2017 Network Traffic Dataset

Total Records
300,000 Network Traffic Records

Total Features
52 Network Traffic Features
1 Target Variable

-Target Column
Attack Type

-Attack Categories
Normal Traffic
DoS
DDoS
Port Scanning
Brute Force
Web Attacks
Bots

## Project Workflow
1. Data Collection
Load dataset using Pandas.
Understand dataset structure.
Verify column names and data types.
Analyze attack category distribution.
2. Data Cleaning
Remove duplicate records.
Handle missing values.
Detect and remove infinite values.
Standardize feature formats.
3. Data Preprocessing
Train-Test Split
Missing Value Imputation
Feature Scaling
Label Encoding
4. Exploratory Data Analysis (EDA)

Performed:

Normal vs Malicious Traffic Analysis
Attack Category Distribution
Packet Length Analysis
Flow Duration Analysis
Correlation Analysis
Traffic Pattern Visualization

Visualizations include:

-Count Plots
-Bar Charts
-Pie Charts
-Histograms
-Scatter Plots
-Correlation Heatmaps
-Box Plots

## Feature Selection

Feature Importance analysis was performed using:

Random Forest Classifier

Top network traffic features were selected based on importance scores to improve model performance and reduce dimensionality.

## Machine Learning Models

The following models were trained and compared:

Logistic Regression-Baseline multiclass model.

Decision Tree-Non-linear classification model.

Random Forest-Ensemble learning algorithm, Feature importance extraction.

K-Nearest Neighbors (KNN)-Distance-based classification algorithm.

XGBoost-Gradient Boosting algorithm, Final best-performing model.

## Hyperparameter Tuning

Randomized Search Cross Validation was applied to optimize:

Logistic Regression
Decision Tree
Random Forest
KNN
XGBoost

-Evaluation Metric
Macro F1 Score-Used to ensure balanced performance across all attack categories.

## Model Evaluation Metrics

The following metrics were used:

Accuracy
Precision
Recall
F1 Score
Classification Report
Confusion Matrix

- Best Model
XGBoost Classifier achieved the highest overall performance and was selected as the final model.

## SHAP

Used for:

Global Feature Importance
Model Explainability
Feature Impact Analysis

## LIME

Used for:

Local Prediction Explanation
Individual Traffic Record Analysis

These techniques help understand why the model predicts specific attack categories.

-- Key Insights
DoS and DDoS attacks represent a large portion of network threats.
Certain packet length and traffic flow features strongly influence attack predictions.
Feature selection significantly improves model efficiency.
XGBoost outperformed traditional machine learning models.
Explainable AI techniques increased trust in model predictions.

## Streamlit Deployment

The trained model can be deployed using Streamlit to:

Upload network traffic records.
Predict attack categories.
Display cyberattack risk levels.
Visualize prediction results.
Provide model explanations.

## Results
Successfully cleaned and preprocessed network traffic data.
Performed comprehensive exploratory data analysis.
Built and compared five machine learning models.
Selected XGBoost as the best-performing classifier.
Generated feature importance rankings.
Applied SHAP and LIME explainability techniques.
Saved the trained model for deployment.
Developed an end-to-end Network Intrusion Detection System

## Future Enhancements
Real-time network traffic monitoring.
Deep Learning-based intrusion detection.
Integration with SIEM platforms.
Live packet capture analysis.
Cloud deployment using AWS or Azure.
Automated threat alert generation.

## Author

Naveena Senthil

## Project Title

Intelligent Network Intrusion Detection and Cyber Attack Classification Using Machine Learning

Domain

Cybersecurity | Machine Learning | Network Intrusion Detection