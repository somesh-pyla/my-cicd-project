from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>My CI/CD Project</title>
    </head>
    <body style="font-family: Arial; text-align: center; background-color: #f0f8ff; padding: 50px;">

        <h1>Welcome to My Automated CI/CD Project!</h1>
        <h2>Build Version: 10</h2>

        <h2>Python Flask Application</h2>

        <p>Docker Container: Running Successfully</p>

        <p>Jenkins CI/CD Pipeline: Ready</p>
         <p>Kubernetes Deployment: Running Successfully</p>
         <p>Pods: 2 Replicas</p>
         <p>Platform: Minikube Kubernetes</p>
         <h3>Application Status: SUCCESS</h3>

    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "my-cicd-project"
    })

@app.route("/version")
def version():
    return jsonify({
        "application": "my-cicd-project",
        "version": "4",
        "status": "deployed",
        "platform": "Minikube Kubernetes"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
# GitHub webhook CI/CD test
