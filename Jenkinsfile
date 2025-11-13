pipeline{
    agent any

    environment {
        DOCKERHUBUSER = "ashunairr"
        IMAGE_NAME = "resilient-app"
    }

    stages{
        stage('Clone Repo'){
            steps{
                git 'https://github.com/ashu-nair/DevOpsResilient.git'
            }
        }
        stage('Build Docker Image'){
            steps{
                script{
                    docker.build("${DOCKERHUBUSER}/${IMAGE_NAME}:latest")
                }
            }
        }
        stage('Login to dockerhub'){
            steps{
                withCredentials([usernamePassword(credentialsId: 'dockerhub_pass', usernameVariable: 'DOCKERHUB_USERNAME', passwordVariable: 'DOCKERHUB_PASSWORD')]) {
                    sh 'echo $DOCKERHUB_PASSWORD | docker login -u $DOCKERHUB_USERNAME --password-stdin'
                }
            }
        }
        stage('Push Image to Dockerhub'){
            steps{
                script{
                    docker.image("${DOCKERHUBUSER}/${IMAGE_NAME}:latest").push()
                }
            }
        }
        stage('Deploy to Kubernetes'){
            steps{
                sh 'kubectl apply -f k8s/deployment.yaml'
                sh 'kubectl apply -f k8s/service.yaml'
            }
        }
    }

}