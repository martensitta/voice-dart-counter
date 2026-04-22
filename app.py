import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    # Wir nutzen Port 8679 für das Dart-Projekt (Padel nutzt 8678)
    app.run(host='0.0.0.0', port=8679, debug=True)
