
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

        stage('Deploy Docker Container') {
            steps {
                echo 'Deploying the new application container...'

                withCredentials([
                    file(
                        credentialsId: 'cloud-student-env',
                        variable: 'ENV_FILE'
                    )
                ]) {
                    bat '''
                        "C:/Program Files/Docker/Docker/resources/bin/docker.exe" rm -f jenkins-student-test >NUL 2>&1

                        "C:/Program Files/Docker/Docker/resources/bin/docker.exe" run -d ^
                            --name jenkins-student-test ^
                            --restart unless-stopped ^
                            --network cloud-student-management_default ^
                            -p 5001:5000 ^
                            --env-file "%ENV_FILE%" ^
                            -e DB_HOST=student_mysql_db ^
                            -e DB_PORT=3306 ^
                            cloud-student-management:%BUILD_NUMBER%

                        if errorlevel 1 exit /b 1

                        echo Deployment command completed.
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
            echo 'Application deployment completed.'
        }

        failure {
            echo 'CI/CD Pipeline failed. Check the console output.'
        }
    }
}
