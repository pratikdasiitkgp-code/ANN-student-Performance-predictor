Student Performance Prediction using ANN
Overview

This project is an end-to-end Machine Learning web application that predicts student performance using an Artificial Neural Network (ANN). The model is trained on student-related academic and lifestyle features and deployed as an interactive Streamlit web application.

Features
Data preprocessing and feature engineering
Artificial Neural Network (ANN) model
Feature scaling using StandardScaler
Real-time prediction through Streamlit UI
Interactive and user-friendly interface
Model deployment ready
Tech Stack
Technology	Usage
Python	Programming Language
Pandas	Data Handling
NumPy	Numerical Operations
Scikit-learn	Preprocessing & Scaling
TensorFlow / Keras	ANN Model
Streamlit	Web Application
Joblib	Saving Scaler
Project Structure
student-performance-prediction/
│
├── data/
│   └── dataset.csv
│
├── model/
│   ├── ann_model.keras
│   └── scaler.pkl
│
├── notebooks/
│   └── model.ipynb
│
├── app.py
├── requirements.txt
└── README.md
Dataset Features

The model uses the following input features:

student_id
age
gender
course
study_hours
class_attendance
internet_access
sleep_hours
sleep_quality
study_method
facility_rating
exam_difficulty
Model Architecture

The ANN model consists of:

Input Layer
Hidden Dense Layers with ReLU activation
Output Layer for prediction

The model was trained using:

Adam Optimizer
Mean Squared Error (MSE) Loss Function
Installation

Clone the repository:

git clone YOUR_GITHUB_REPO_LINK

Move into project directory:

cd student-performance-prediction

Install dependencies:

pip install -r requirements.txt
Run the Application

Start the Streamlit application:

streamlit run app.py
Sample Workflow
Enter student details
Click on "Predict Performance"
Model predicts student performance score instantly
Future Improvements
Add advanced visualizations
Improve ANN accuracy using hyperparameter tuning
Deploy on Streamlit Cloud
Add authentication system
Add downloadable prediction reports
Results

The ANN model successfully predicts student performance based on academic and lifestyle factors with real-time interaction through a web interface.

Author

Pratik Das
M.Tech, IIT Kharagpur
AI/ML & Data Science Enthusiast