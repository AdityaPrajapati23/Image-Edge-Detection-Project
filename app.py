from flask import Flask, render_template, request
import os
from edge import detect_edges

app = Flask(__name__)

UPLOAD_FOLDER = 'upload'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['image']
    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        detect_edges(filepath)
        return render_template('index.html', uploaded=True)
    return render_template('index.html', uploaded=False)

if __name__ == "__main__":
    app.run(debug=True)