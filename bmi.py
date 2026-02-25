from flask import Flask, render_template, request
import os

app = Flask(__name__, template_folder=os.getcwd())

@app.route('/', methods=['GET', 'POST'])
def bmi():
    result = None
    category = None

    if request.method == 'POST':
        weight = float(request.form['weight'])
        height = float(request.form['height']) / 100

        bmi_value = weight / (height ** 2)
        result = round(bmi_value, 2)

        if bmi_value < 18.5:
            category = "น้ำหนักน้อย"
        elif 18.5 <= bmi_value < 23:
            category = "ปกติ"
        elif 23 <= bmi_value < 25:
            category = "น้ำหนักเกิน"
        elif 25 <= bmi_value < 30:
            category = "อ้วนระดับ 1"
        else:
            category = "อ้วนระดับ 2"

    return render_template("index.html", result=result, category=category)

if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5500, debug=True)