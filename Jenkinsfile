
pipeline {
    agent any

    options {
        timestamps()
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout Source Code') {
            steps {
                echo 'Fetching project from GitHub...'
                checkout scm
            }
        }

        stage('Verify Project Files') {
            steps {
                echo 'Checking required project files...'

                bat '''
                    if not exist app.py exit /b 1
                    if not exist Dockerfile exit /b 1
                    if not exist requirements.txt exit /b 1
                    if not exist docker-compose.yml exit /b 1

                    echo All required files are present.
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'

                bat '''
                    "C:/Program Files/Docker/Docker/resources/bin/docker.exe" build -t cloud-student-management:%BUILD_NUMBER% .
                '''
            }
        }
    }

    post {
        success {
            echo 'CI Pipeline completed successfully!'
        }

        failure {
            echo 'CI Pipeline failed. Check the console output.'
        }
    }
}
