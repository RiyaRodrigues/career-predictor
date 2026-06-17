from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(
    open("model/career_model.pkl", "rb")
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    values = np.array([
        [
            data["cgpa"],
            data["programming"],
            data["communication"],
            data["maths"],
            data["ai_interest"]
        ]
    ])

    prediction = model.predict(values)[0]

    skills = {
        "AI Engineer":[
            "Python",
            "Machine Learning",
            "Deep Learning"
        ],
        "Data Scientist":[
            "Python",
            "SQL",
            "Data Analysis"
        ],
        "Software Engineer":[
            "Java",
            "DSA",
            "OOP"
        ],
        "Web Developer":[
            "HTML",
            "CSS",
            "JavaScript"
        ]
    }

    return jsonify({
        "career": prediction,
        "skills": skills.get(
            prediction,
            ["Learn More Skills"]
        )
    })

if __name__ == "__main__":
    app.run(debug=True)