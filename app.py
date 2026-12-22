import pandas as pd
import joblib
import csv
import os
from flask import Flask, render_template, request, send_file

app = Flask(__name__)
HISTORY_FILE = "data/prediction_history.csv"
print("HISTORY FILE PATH:", os.path.abspath(HISTORY_FILE))

def save_prediction(input_data, result):
    file_exists = os.path.exists(HISTORY_FILE)

    with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(HISTORY_FILE) == 0:
            writer.writerow([
                "Age",
                "School",
                "Gender",
                "Study Time",
                "Past Failures",
                "Absences",
                "G1",
                "G2",
                "Prediction"
            ])

        writer.writerow([
            input_data["age"],
            input_data["school"],
            input_data["sex"],
            input_data["studytime"],
            input_data["failures"],
            input_data["absences"],
            input_data["G1"],
            input_data["G2"],
            result
        ])

# Load trained model and preprocessing files
model = joblib.load("models/random_forest.pkl")
scaler = joblib.load("models/scaler.pkl")
feature_names = joblib.load("models/feature_names.pkl")


@app.route("/")
def home():
    history = []

    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            history = list(reader)

    return render_template("index.html", history=history)



@app.route("/download")
def download_history():
    if os.path.exists(HISTORY_FILE):
        return send_file(
            HISTORY_FILE,
            as_attachment=True,
            download_name="prediction_history.csv"
        )
    return "Prediction history file not found!"
@app.route("/predict", methods=["POST"])
def predict():
    try:
        studytime = int(request.form["studytime"])
        failures = int(request.form["failures"])
        absences = int(request.form["absences"])
        g1 = int(request.form["g1"])
        g2 = int(request.form["g2"])
        age = int(request.form["age"])

        school = request.form["school"]
        sex = request.form["sex"]

        input_data = {
            "age": age,
            "school": school,
            "sex": sex,
            "studytime": studytime,
            "failures": failures,
            "absences": absences,
            "G1": g1,
            "G2": g2,
        }

        if "school_MS" in feature_names:
            input_data["school_MS"] = 1 if school == "MS" else 0

        if "sex_M" in feature_names:
            input_data["sex_M"] = 1 if sex == "M" else 0

        input_df = pd.DataFrame([input_data])
        input_df = input_df.reindex(columns=feature_names, fill_value=0)

        scaled_data = scaler.transform(input_df)
        prediction = model.predict(scaled_data)[0]

        result = (
            "Good Academic Performance"
            if prediction == 1
            else "Needs Academic Support"
        )

        save_prediction(input_data, result)
        print("PREDICTION SAVED:", input_data, result)

        history = []

        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                history = list(reader)

        return render_template(
            "index.html",
            prediction=result,
            history=history
        )

    except Exception as e:
        print("ERROR:", e)
        return render_template("index.html", prediction=f"Error: {e}")
if __name__ == "__main__":
    app.run(debug=True)

