
pipeline {
    agent any

    options {
        timestamps()
        skipDefaultCheckout(true)
    }

    environment {
        EC2_HOST = '13.203.224.59'
        EC2_USER = 'ubuntu'
        SSH_EXE = 'C:/Windows/System32/OpenSSH/ssh.exe'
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
                    if not exist .dockerignore exit /b 1

                    echo All required files are present.
                '''
            }
        }

        stage('Deploy to AWS EC2') {
            steps {
                withCredentials([
                    file(
                        credentialsId: 'ec2-ssh-key',
                        variable: 'SSH_KEY'
                    )
                ]) {
                    bat '''
                        icacls "%SSH_KEY%" /inheritance:r
                        if errorlevel 1 exit /b 1

                        icacls "%SSH_KEY%" /grant:r "SYSTEM:(R)"
                        if errorlevel 1 exit /b 1

                        "%SSH_EXE%" ^
                        -i "%SSH_KEY%" ^
                        -o BatchMode=yes ^
                        -o StrictHostKeyChecking=yes ^
                        -o ConnectTimeout=20 ^
                        %EC2_USER%@%EC2_HOST% ^
                        "cd ~/cloud-student-management && git pull --ff-only origin main && docker compose config -q && docker compose build web && docker compose up -d --no-deps web"
                    '''
                }
            }
        }

        stage('Verify Deployment') {
            steps {
                withCredentials([
                    file(
                        credentialsId: 'ec2-ssh-key',
                        variable: 'SSH_KEY'
                    )
                ]) {
                    bat '''
                        icacls "%SSH_KEY%" /inheritance:r
                        if errorlevel 1 exit /b 1

                        icacls "%SSH_KEY%" /grant:r "SYSTEM:(R)"
                        if errorlevel 1 exit /b 1

                        "%SSH_EXE%" ^
                        -i "%SSH_KEY%" ^
                        -o BatchMode=yes ^
                        -o StrictHostKeyChecking=yes ^
                        -o ConnectTimeout=20 ^
                        %EC2_USER%@%EC2_HOST% ^
                        "docker compose -f ~/cloud-student-management/docker-compose.yml ps"
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'AWS EC2 deployment completed successfully!'
            echo 'Cloud Student Management is updated.'
        }

        failure {
            echo 'Deployment failed. Check the Jenkins console output.'
        }
    }
}
