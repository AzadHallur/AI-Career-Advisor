from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    interest = request.form['interest']
    skill = request.form['skill']
    goal = request.form['goal']

    recommendations = []

    # Simple rule-based logic (can be expanded with ML model later)
    if interest == "software" and skill == "programming":
        recommendations.append("Software Development")
        recommendations.append("Web/Mobile App Development")
    if interest == "data" and skill in ["maths", "programming"]:
        recommendations.append("Data Science")
        recommendations.append("Machine Learning")
    if interest == "security":
        recommendations.append("Cybersecurity")
    if interest == "cloud" and skill in ["networking", "programming"]:
        recommendations.append("Cloud Computing")
        recommendations.append("DevOps")
    if interest == "ai":
        recommendations.append("Artificial Intelligence")
        recommendations.append("Research & Development")

    # Fallback
    if not recommendations:
        recommendations.append("General Software Engineering")

    return render_template("result.html", recommendations=recommendations)

if __name__ == "__main__":
    app.run(debug=True)
