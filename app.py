from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.json
        
        eng_marks = int(data.get('english', 0))
        math_marks = int(data.get('math', 0))
        science_marks = int(data.get('science', 0))
        kiswahili_marks = int(data.get('swahili', 0))
        social_marks = int(data.get('social', 0))
        
        # Calculate total and average (5 subjects like in main.py)
        total = eng_marks + math_marks + science_marks + kiswahili_marks + social_marks
        average = total / 5
        
        # Determine grade based on your logic
        if average >= 90:
            grade = "EE1"
        elif average >= 76:
            grade = "EE2"
        elif average >= 61:
            grade = "ME1"
        elif average >= 54:
            grade = "ME2"
        elif average >= 40:
            grade = "AE1"
        elif average >= 30:
            grade = "AE2"
        elif average >= 20:
            grade = "BE1"
        else:
            grade = "BE2"
        
        return jsonify({
            'total': total,
            'average': round(average, 2),
            'grade': grade
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
