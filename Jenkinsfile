pipeline {
    agent any

    environment {
        // Docker Hub username
        DOCKERHUB_USERNAME = 'emma033'

        // Images names
        BACKEND_IMAGE  = "${DOCKERHUB_USERNAME}/backend"
        FRONTEND_IMAGE = "${DOCKERHUB_USERNAME}/frontend"

        // Tag basé sur le numéro de build Jenkins
        TAG = "${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                echo '📥 Cloning repository...'
                git branch: 'main',
                    credentialsId: 'github-credentials',
                    url: 'https://github.com/Imane-ha/project-devops.git'
            }
        }

        stage('Build Backend Image') {
            steps {
                echo '🐳 Building Backend image...'
                dir('backend') {
                    sh """
                        docker build -t ${BACKEND_IMAGE}:latest .
                        docker tag ${BACKEND_IMAGE}:latest ${BACKEND_IMAGE}:${TAG}
                    """
                }
            }
        }

        stage('Build Frontend Image') {
            steps {
                echo '🐳 Building Frontend image...'
                dir('frontend') {
                    sh """
                        docker build -t ${FRONTEND_IMAGE}:latest .
                        docker tag ${FRONTEND_IMAGE}:latest ${FRONTEND_IMAGE}:${TAG}
                    """
                }
            }
        }

        stage('Login to Docker Hub') {
            steps {
                echo '🔐 Logging into Docker Hub...'
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    sh '''
                        echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin
                    '''
                }
            }
        }

        stage('Push Images') {
            steps {
                echo '🚀 Pushing images to Docker Hub...'
                sh """
                    docker push ${BACKEND_IMAGE}:latest
                    docker push ${BACKEND_IMAGE}:${TAG}
                    docker push ${FRONTEND_IMAGE}:latest
                    docker push ${FRONTEND_IMAGE}:${TAG}
                """
            }
        }

        stage('Cleanup') {
            steps {
                echo '🧹 Cleaning local Docker images...'
                sh """
                    docker rmi ${BACKEND_IMAGE}:latest ${BACKEND_IMAGE}:${TAG} || true
                    docker rmi ${FRONTEND_IMAGE}:latest ${FRONTEND_IMAGE}:${TAG} || true
                """
            }
        }
    }

    post {
        always {
            sh 'docker logout || true'
        }
        success {
            echo '✅ Pipeline completed successfully!'
        }
        failure {
            echo '❌ Pipeline failed — check logs.'
        }
    }
}
