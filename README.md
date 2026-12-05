\# Cloud Student Management System



A cloud-deployed student management web application built using \*\*Python Flask, MySQL, Docker, AWS EC2, and Jenkins CI/CD\*\*.



The project demonstrates how to containerize a web application, deploy it to AWS, and automate deployment whenever new code is pushed to GitHub.



\## Features



\- Add new student records

\- View all student records

\- Search students by name or email

\- Delete student records

\- Validate duplicate email addresses

\- Store student data in MySQL

\- Run the application using Docker containers

\- Automatically deploy updates through Jenkins CI/CD



\## Technology Stack



| Category | Technologies |

|---|---|

| Backend | Python, Flask |

| Database | MySQL 8.0 |

| Containerization | Docker, Docker Compose |

| CI/CD | Jenkins |

| Cloud Platform | AWS EC2 |

| Operating System | Ubuntu 24.04 LTS |

| Version Control | Git, GitHub |

| Production Server | Gunicorn |



\## Architecture



```text

&#x20;                Developer

&#x20;                    |

&#x20;                    | Git Push

&#x20;                    v

&#x20;              GitHub Repository

&#x20;                    |

&#x20;                    | SCM Polling

&#x20;                    v

&#x20;                Jenkins

&#x20;                    |

&#x20;             CI/CD Pipeline

&#x20;                    |

&#x20;             SSH Connection

&#x20;                    |

&#x20;                    v

&#x20;               AWS EC2

&#x20;              Ubuntu Server

&#x20;                    |

&#x20;             Docker Compose

&#x20;                /       \\

&#x20;               /         \\

&#x20;       Flask Web App    MySQL Database

&#x20;         (Gunicorn)       (MySQL 8.0)

&#x20;               \\             /

&#x20;                \\           /

&#x20;                 Persistent

&#x20;                 Data Volume

```



\## Project Structure



```text

Cloud-Student-Management/

│

├── app.py

├── requirements.txt

├── Dockerfile

├── docker-compose.yml

├── Jenkinsfile

├── .dockerignore

├── .gitignore

│

├── templates/

│   └── index.html

│

└── static/

&#x20;   └── style.css

```



\## Run Locally Using Docker



\### Prerequisites



\- Git

\- Docker Desktop

\- Docker Compose



\### 1. Clone the repository



```bash

git clone https://github.com/abhisheksharma-byte/cloud-student-management.git

cd cloud-student-management

```



\### 2. Create the environment file



Create a file named `.env` in the project root.



Add your own local development values:



```env

DB\_NAME=cloud\_student\_db

DB\_USER=student\_user

DB\_PASSWORD=replace\_with\_a\_strong\_password

MYSQL\_ROOT\_PASSWORD=replace\_with\_another\_strong\_password

SECRET\_KEY=replace\_with\_a\_long\_random\_secret

```



Do not commit `.env` to GitHub.



\### 3. Build and start the containers



```bash

docker compose up -d --build

```



\### 4. Check container status



```bash

docker compose ps

```



\### 5. Open the application



Visit:



```text

http://localhost

```



\## AWS EC2 Deployment



The application is deployed on an AWS EC2 Ubuntu 24.04 instance.



Deployment overview:



1\. Launch an Ubuntu EC2 instance.

2\. Install Docker and Docker Compose.

3\. Clone the GitHub repository.

4\. Configure environment variables on the EC2 instance.

5\. Build and start the application using Docker Compose.

6\. Access the application through the EC2 public IP.



\## Jenkins CI/CD Pipeline



Jenkins automates the deployment process whenever changes are pushed to the GitHub repository.



The Jenkins job uses SCM polling to detect changes on the `main` branch.



\### Pipeline Stages



1\. \*\*Checkout Source Code\*\* — Fetches the latest code from GitHub.

2\. \*\*Verify Project Files\*\* — Checks that required application and Docker files exist.

3\. \*\*Deploy to AWS EC2\*\* — Connects to EC2 over SSH, pulls the latest code, validates the Compose configuration, builds the web image, and updates the application.

4\. \*\*Verify Deployment\*\* — Checks the status of the application and database containers.



\### CI/CD Workflow



```text

Code Changes

&#x20;    |

&#x20;    v

Git Commit and Push

&#x20;    |

&#x20;    v

GitHub Main Branch

&#x20;    |

&#x20;    v

Jenkins SCM Polling

&#x20;    |

&#x20;    v

Jenkins Pipeline

&#x20;    |

&#x20;    v

SSH to AWS EC2

&#x20;    |

&#x20;    v

Pull Latest Code

&#x20;    |

&#x20;    v

Docker Build

&#x20;    |

&#x20;    v

Deploy Updated Container

&#x20;    |

&#x20;    v

Verify Deployment

```



\## Environment Variables



The application uses the following environment variables:



| Variable | Purpose |

|---|---|

| DB\_NAME | Database name |

| DB\_USER | Database username |

| DB\_PASSWORD | Database password |

| MYSQL\_ROOT\_PASSWORD | MySQL root password |

| SECRET\_KEY | Flask application secret |



Actual secret values must be configured securely on the deployment server and must never be committed to the repository.



\## Security Considerations



\- Sensitive environment variables are stored outside the Git repository.

\- `.env` is excluded from version control.

\- The MySQL database is not directly exposed through a public host port.

\- SSH access to EC2 is restricted to an approved IP address.

\- Jenkins uses a stored SSH credential for deployment.

\- The application is served through Gunicorn rather than Flask's development server.



\*\*Note:\*\* HTTPS configuration is not included in the current deployment.



\## Live Application



The application is hosted on AWS EC2.



\[Open Cloud Student Management](http://13.203.224.59)



\## Screenshots





### Student Management Dashboard

![Cloud Student Management Dashboard](screenshots/dashboard.png)

### Jenkins CI/CD Pipeline — Successful Deployment

![Jenkins Successful Deployment](screenshots/jenkins-success.png)



\- Student management dashboard

\- Add student functionality

\- Student search functionality

\- Jenkins successful pipeline execution

\- Docker containers running on EC2



\## Learning Outcomes



Through this project, I gained practical experience with:



\- Building a Flask web application connected to MySQL

\- Containerizing applications using Docker

\- Managing multi-container applications with Docker Compose

\- Deploying applications on AWS EC2

\- Configuring Jenkins pipelines

\- Automating deployments using GitHub SCM polling and SSH

\- Verifying application deployments on a cloud server



\## Author



\*\*Abhishek Sharma\*\*



GitHub: \[abhisheksharma-byte](https://github.com/abhisheksharma-byte)

