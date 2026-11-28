from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>CI/CD Pipeline Project</h1>
    <p>GitHub Actions and Docker</p>
    <p>Automated Deployment Project</p>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "cicd-pipeline"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
