from flask import Flask # pyright: ignore[reportMissingImports]
app = Flask(__name__)

@app.route('/')
def index():
    return "welcome again"



if __name__ == "__main__":
    app.run(debug=True)
