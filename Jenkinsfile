
pipeline {
    agent any

    environment {
        CI = 'true'
        PYTHON = 'C:\\Users\\ASUS\\AppData\\Local\\Python\\pythoncore-3.14-64\\python.exe'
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

                bat '''
                    if not exist "%PYTHON%" (
                        echo Python executable not found!
                        exit /b 1
                    )

                    "%PYTHON%" --version

                    if not exist ".venv\\Scripts\\python.exe" (
                        "%PYTHON%" -m venv .venv
                    )

                    ".venv\\Scripts\\python.exe" -m pip install --upgrade pip

                    ".venv\\Scripts\\python.exe" -m pip install -r requirements.txt
                '''
            }
        }

        stage('Run PAI ERP Login Test') {
            steps {
                echo 'Executing Selenium login automation'

                bat '''
                    if not exist reports mkdir reports

                    ".venv\\Scripts\\python.exe" -m pytest -v -s --junitxml=reports\\junit.xml
                '''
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
