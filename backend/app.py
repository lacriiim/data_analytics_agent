

import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
from werkzeug.utils import secure_filename
from database import init_db, save_dataset, get_datasets, save_analysis, get_analyses
from agent import DataAnalyticsAgent

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB

ALLOWED_EXTENSIONS = {'csv'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.before_request
def initialize_database():
    init_db()

@app.route('/api/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        df = pd.read_csv(filepath)
        row_count = len(df)
        column_names = df.columns.tolist()

        save_dataset(filename, filepath, row_count, column_names)

        return jsonify({"message": "File uploaded successfully"}), 201
    else:
        return jsonify({"error": "Invalid file type"}), 400

@app.route('/api/datasets', methods=['GET'])
def list_datasets():
    datasets = get_datasets()
    return jsonify(datasets)

@app.route('/api/analyze', methods=['POST'])
def analyze_dataset():
    data = request.get_json()
    dataset_id = data.get('dataset_id')
    query = data.get('query')

    datasets = get_datasets()
    dataset = next((ds for ds in datasets if ds['id'] == dataset_id), None)

    if not dataset:
        return jsonify({"error": "Dataset not found"}), 404

    agent = DataAnalyticsAgent()
    result = agent.invoke(dataset, query)
    save_analysis(dataset_id, query, result)

    return jsonify({"result": result})

@app.route('/api/analyses/<int:dataset_id>', methods=['GET'])
def get_analysis_history(dataset_id):
    analyses = get_analyses(dataset_id)
    return jsonify(analyses)

if __name__ == '__main__':
    app.run(debug=True)
