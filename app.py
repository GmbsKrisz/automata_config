"""
app.py – Flask szerver a Switch Konfigurátor GUI-hoz
Indítás: python app.py
"""

from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
import config_script

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/run', methods=['POST'])
def api_run():
    result = config_script.run()
    return jsonify(result), (200 if result['success'] else 500)

if __name__ == '__main__':
    print("=" * 45)
    print("  Switch Konfigurátor – http://localhost:5000")
    print("=" * 45)
    app.run(host='0.0.0.0', port=5000, debug=False)
