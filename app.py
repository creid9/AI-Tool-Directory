#!/usr/bin/env python3
"""
AI Tools Hub
A central home page linking to all personal AI tools.
Run with: python app.py
Then open: http://localhost:5000
"""

from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    print("\n" + "="*52)
    print("  AI Tools Hub is running.")
    print("  Open:  http://localhost:5050")
    print("="*52 + "\n")
    app.run(debug=False, port=5050, host='127.0.0.1')
