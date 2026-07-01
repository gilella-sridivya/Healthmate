from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/symptom')
def symptom():
    return render_template('symptom.html')

@app.route('/medicine')
def medicine():
    return render_template('medicine.html')

@app.route('/diet')
def diet():
    return render_template('diet.html')

@app.route('/bmi')
def bmi():
    return render_template('bmi.html')

@app.route('/calculate_bmi', methods=['POST'])
def calculate_bmi():
    weight = float(request.form['weight'])
    height = float(request.form['height'])
    bmi = weight / (height * height)
    if bmi < 18.5:
        status = "Underweight"
        tip = "Consider increasing caloric intake with nutrient-rich foods."
    elif bmi < 25:
        status = "Normal Weight"
        tip = "Great! Maintain your current healthy lifestyle."
    elif bmi < 30:
        status = "Overweight"
        tip = "Regular exercise and a balanced diet can help."
    else:
        status = "Obese"
        tip = "Please consult a healthcare professional for guidance."
    return jsonify({"bmi": round(bmi, 2), "status": status, "tip": tip})

if __name__ == "__main__":
    app.run(debug=True)