
pipeline {
    agent any

    environment {
        IMAGE = "my-cicd-project:build-${BUILD_NUMBER}"
        KUBECONFIG = "/var/lib/jenkins/.kube/config"
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code from GitHub'
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Flask application image'
                sh '''
                    docker build -t "$IMAGE" .
                '''
            }
        }

        stage('Test Application') {
            steps {
                echo 'Testing Flask application'

                sh '''
                    docker run --rm "$IMAGE" python -c '
from app import app
client = app.test_client()
response = client.get("/health")
assert response.status_code == 200
assert response.get_json()["status"] == "healthy"
print("Flask health test passed!")
'
                '''
            }
        }

        stage('Load Image into Minikube') {
            steps {
                echo 'Importing Docker image into Minikube'

                sh '''
                    docker save "$IMAGE" | \
                    docker exec -i minikube \
                    ctr -n k8s.io images import -
                '''
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                echo 'Deploying application to Kubernetes'

                sh '''
                    kubectl set image \
                    deployment/my-cicd-project \
                    flask-app="$IMAGE" \
                    --kubeconfig="$KUBECONFIG"
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                echo 'Checking Kubernetes rollout'

                sh '''
                    kubectl rollout status \
                    deployment/my-cicd-project \
                    --timeout=120s \
                    --kubeconfig="$KUBECONFIG"

                    kubectl get pods \
                    --kubeconfig="$KUBECONFIG"
                '''
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: CI/CD pipeline completed!'
        }

        failure {
            echo 'FAILURE: Please check Jenkins console output.'
        }
    }
}
