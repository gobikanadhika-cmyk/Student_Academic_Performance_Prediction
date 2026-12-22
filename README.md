Student Academic Performance Prediction

1. Project Overview

Student Academic Performance Prediction is a Machine Learning-based web application developed to classify students' academic performance using their academic and personal information.

The system predicts whether a student belongs to:

- Good Academic Performance
- Needs Academic Support

This project is designed as a supportive tool to help identify students who may benefit from additional academic guidance.

2. Dataset Information

- Dataset: UCI Student Performance Dataset
- File: "student-por.csv"
- Total Records: 649
- Target Variable: G3 (Final Grade)
- Dataset Format: CSV

Classification Criteria

- G3 >= 10: Good Academic Performance
- G3 < 10: Needs Academic Support

3. Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- HTML
- CSS

4. Machine Learning Algorithms

Three Machine Learning algorithms are implemented:

1. Logistic Regression
2. Decision Tree
3. Random Forest

5. Project Features

- Student academic performance prediction
- Machine Learning-based classification
- Multiple algorithm evaluation
- Student details input form
- Prediction result display
- Prediction history storage
- Prediction history table
- CSV download functionality
- User-friendly web interface

6. Model Evaluation Results

Algorithm| Accuracy
Logistic Regression| 90%
Decision Tree| 83.08%
Random Forest| 90.77%

Best-performing model in the current evaluation: Random Forest.

7. Input Parameters

The prediction form uses student information such as:

- Age
- School
- Gender
- Study Time
- Past Failures
- Absences
- First Period Grade (G1)
- Second Period Grade (G2)

8. Project Folder Structure

Student_Academic_Performance_Prediction/
│
├── data/
│   ├── student-por.csv
│   ├── inspect_data.py
│   ├── prepare_data.py
│   ├── train_model.py
│   └── prediction_history.csv
│
├── models/
│   ├── logistic_regression.pkl
│   ├── decision_tree.pkl
│   ├── random_forest.pkl
│   ├── scaler.pkl
│   └── feature_names.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   └── css/
│       └── style.css
│
├── reports/
│   └── model_evaluation.txt
│
├── app.py
├── requirements.txt
└── README.md

9. Installation Requirements

Install Python and the required libraries.

pip install flask pandas numpy scikit-learn matplotlib

10. How to Run the Project

Step 1: Open the project folder in VS Code.

Step 2: Open the terminal.

Step 3: Run the Flask application.

py app.py

Step 4: Open the application in your browser.

http://127.0.0.1:5000

Step 5: Enter student details and click the Predict button.

11. Limitations and Future Enhancements

Limitations

- Predictions depend on the selected dataset and trained models.
- Model performance may vary with different student data.
- Predictions should not be treated as definitive judgments of student ability.

Future Enhancements

- Add more student datasets.
- Improve model performance and evaluation.
- Develop visual analytics dashboards.
- Add student progress tracking.
- Explore additional Machine Learning algorithms.

12. Conclusion

The Student Academic Performance Prediction project demonstrates how Machine Learning can be used to classify academic performance.

The application combines Python, Flask, and Machine Learning algorithms to provide predictions and maintain prediction history.

This system can serve as a supportive academic analysis tool.

Project Status

- Dataset selected and implemented.
- Machine Learning models trained.
- Flask web application developed.
- Prediction history and CSV download implemented.
- Mentor approval: Pending.