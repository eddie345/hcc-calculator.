from flask import Flask, render_template, request

app = Flask(__name__)

def get_class_honors(score, mode):
    # (Keep your same logic function here...)
    if mode == "GPA":
        if score >= 3.60: return "First Class"
        elif score >= 3.00: return "Second Class Upper"
        elif score >= 2.00: return "Second Class Lower"
        else: return "Pass/Third Class"
    elif mode == "CWA":
        if score >= 70: return "First Class"
        elif score >= 60: return "Second Class Upper"
        elif score >= 50: return "Second Class Lower"
        else: return "Pass/Third Class"

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    honors = None
    if request.method == 'POST':
        score = float(request.form['score'])
        mode = request.form['mode']
        if mode == "CWA":
            gpa = round((score * 4) / 100, 2)
            result = f"{gpa} GPA"
            honors = get_class_honors(gpa, "GPA")
        else:
            cwa = round((score * 100) / 4, 2)
            result = f"{cwa} CWA"
            honors = get_class_honors(cwa, "CWA")
    
    # This line now looks for 'index.html' inside the 'templates' folder
    return render_template('index.html', result=result, honors=honors)

if __name__ == '__main__':
    app.run(debug=True)