from flask import Flask, render_template, request

app = Flask(__name__)

def calculate_bmi(weight_kg, height_cm):
    try:
        h_m = height_cm / 100.0
        bmi = weight_kg / (h_m * h_m)
        return round(bmi, 2)
    except Exception:
        return None

def bmi_category(bmi):
    if bmi is None:
        return ("Unknown", "unknown")
    if bmi < 18.5:
        return ("Underweight", "underweight")
    if 18.5 <= bmi < 24.9:
        return ("Normal", "normal")
    if 25 <= bmi < 29.9:
        return ("Overweight", "overweight")
    return ("Obese", "obese")

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    css_class = None
    if request.method == "POST":
        try:
            weight = float(request.form.get("weight", 0))
            height = float(request.form.get("height", 0))
            bmi = calculate_bmi(weight, height)
            category, css_class = bmi_category(bmi)
            result = {"bmi": bmi, "category": category}
        except ValueError:
            result = None
            category = "Invalid input"
            css_class = "unknown"
    return render_template("index.html", result=result, css_class=css_class)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
