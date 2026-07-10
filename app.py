from flask import Flask

app = Flask(__name__)

RULER_X_START = 0
RULER_X_END = 100

SEAM_X_START = 100
SEAM_X_END = 200

if __name__ == "__main__":
    app.run(debug=True)
