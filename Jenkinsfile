
pipeline {
    agent any

    environment {
        CI = 'true'
    }

    stages {
        stage('Checkout Code') {
            steps {
                echo 'Getting code from GitHub'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing Python dependencies'
                bat 'python --version'
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Run PAI ERP Login Test') {
            steps {
                withCredentials([
                    string(credentialsId: 'pai-employee-id', variable: 'PAI_EMPLOYEE_ID'),
                    string(credentialsId: 'pai-password', variable: 'PAI_PASSWORD')
                ]) {
                    echo 'Executing Selenium login automation'
                    bat 'if not exist reports mkdir reports'
                    bat 'python -m pytest -v -s --junitxml=reports\\junit.xml'
                }
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'reports/junit.xml'
            echo 'PAI ERP automation execution completed'
        }
    }
}
