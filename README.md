# CI/CD Pipeline Automation with GitHub Actions & Docker

**Automated Testing | Docker Build | Security Scanning | Docker Hub Publishing | Local Deployment**

## Project Overview

This project demonstrates an end-to-end CI/CD pipeline using **GitHub Actions, Docker, and Docker Hub** to automate the testing, building, security scanning, and publishing of a Python Flask application.

Whenever code is pushed to the `main` branch or a pull request is created, GitHub Actions automatically executes code-quality checks, unit tests, Docker image building, and Trivy security scanning. After the checks complete, the Docker image is published to Docker Hub.

The published image is then pulled and deployed locally using Docker and Docker Compose.

The project is designed to demonstrate practical DevOps skills without requiring cloud infrastructure or paid cloud services.

## Project Objectives

- Build an automated CI/CD pipeline using GitHub Actions.
- Perform Python code-quality checks using Ruff.
- Run automated unit tests using Pytest.
- Build a lightweight Docker image.
- Scan Docker images using Trivy.
- Automatically publish Docker images to Docker Hub.
- Deploy the published image locally using Docker.
- Manage application deployment using Docker Compose.
- Verify application availability through a health-check endpoint.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Flask | Web application framework |
| Git & GitHub | Version control and source-code management |
| GitHub Actions | CI/CD automation |
| Pytest | Automated application testing |
| Ruff | Python code-quality checks |
| Docker | Containerization |
| Docker Compose | Container deployment and management |
| Trivy | Container image security scanning |
| Docker Hub | Container image registry |
| Ubuntu on WSL2 | Local development environment |

## Architecture Diagram


```mermaid
flowchart TD
    A[Developer] --> B[GitHub Repository]
    B --> C[GitHub Actions Workflow]

    C --> D[Install Dependencies]
    D --> E[Ruff Code Quality Check]
    E --> F[Pytest Automated Tests]
    F --> G[Build Docker Image]
    G --> H[Trivy Security Scan]
    H --> I[Docker Hub Authentication]
    I --> J[Push Image to Docker Hub]

    J --> K[Pull Published Image]
    K --> L[Local Docker Deployment]
    K --> M[Docker Compose Deployment]

    L --> N[Flask Application]
    M --> N
    N --> O[Health Check Endpoint]
```
![CI/CD Project Architecture](screenshots/architecture-diagram.jfif)

## CI/CD Workflow

The GitHub Actions workflow automates the following stages:

### 1. Source Code Checkout
- Retrieves the latest project code from GitHub.
- Uses the `actions/checkout` action.

### 2. Python Environment Setup
- Configures Python 3.12.
- Installs application and development dependencies.

### 3. Code Quality Check
- Uses Ruff to identify Python code-quality issues.
- Executes `ruff check app tests`.

### 4. Automated Testing
- Uses Pytest to execute application tests.
- Validates the homepage and health-check endpoint.

### 5. Docker Image Build
- Builds the application image using the project Dockerfile.
- Uses the tag:

`misbahbanu64/cicd-pipeline-app:latest`

### 6. Container Security Scanning
- Uses Trivy to scan the Docker image.
- Checks for CRITICAL, HIGH, MEDIUM, and LOW severity vulnerabilities.
- The workflow is configured to continue even when findings are reported, so a successful workflow does not necessarily mean zero vulnerabilities.

### 7. Docker Hub Authentication
- Authenticates using GitHub repository secrets.
- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`

Sensitive credentials are stored in GitHub Actions Secrets instead of being hardcoded in the workflow.

### 8. Docker Image Publishing
- Uses Docker Build Push Action.
- Automatically publishes the image to Docker Hub with the `latest` tag.

**Docker Hub Repository:**  
https://hub.docker.com/r/misbahbanu64/cicd-pipeline-app

## Application Details

The project contains a lightweight Python Flask application.

### Homepage

The homepage displays the project title and basic application information.

### Health Check Endpoint

Endpoint:

`/health`

Example response:

```json
{
  "status": "healthy",
  "application": "cicd-pipeline"
}
```

This endpoint helps verify that the application is responding correctly.

## Docker Implementation

The application is containerized using a lightweight Python base image.

Docker implementation includes:

- Python 3.12 slim base image.
- Dependency installation.
- Non-root application user.
- Exposed application port 5000.
- Docker image build and execution.

### Build Docker Image

```bash
docker build -t cicd-pipeline-app:latest .
```

### Run Docker Container

```bash
docker run -d \
  --name cicd-pipeline-deploy \
  -p 5001:5000 \
  misbahbanu64/cicd-pipeline-app:latest
```

### Verify Container

```bash
docker ps
```

Open the application:

`http://localhost:5001`

Health check:

`http://localhost:5001/health`

## Docker Compose Deployment

Docker Compose is used to manage the application container through a declarative YAML configuration.

The Compose configuration pulls the published Docker Hub image rather than building a separate local image.

### Start Application

```bash
docker compose -f deployment/docker-compose.yml up -d
```

### Check Running Services

```bash
docker compose -f deployment/docker-compose.yml ps
```

### View Logs

```bash
docker compose -f deployment/docker-compose.yml logs
```

### Stop Application

```bash
docker compose -f deployment/docker-compose.yml down
```

Application URL:

`http://localhost:5002`

Health check:

`http://localhost:5002/health`

## Project Screenshots

The following screenshots provide evidence of the implementation and successful execution of the project.

### Application and Testing

| Screenshot | Description |
|---|---|
| ![Application Homepage](screenshots/01-application-homepage.png) | Application homepage |
| ![Pytest Results](screenshots/02-pytest-results.png) | Automated test results |
| ![Health Check](screenshots/03-health-check-success.png) | Application health endpoint |
| ![GitHub Actions CI](screenshots/04-github-actions-ci-success.png) | Successful CI workflow |

### Docker and Security Scanning

| Screenshot | Description |
|---|---|
| ![Docker Health Check](screenshots/05-Docker-Health-Check.png) | Docker application health check |
| ![Trivy Security Scan](screenshots/06-trivy-security-scan.png) | Trivy security scan |
| ![Initial Trivy Scan](screenshots/07-trivy-initial-security-scan.png) | Initial image scan |
| ![GitHub Actions Trivy](screenshots/08-github-actions-docker-trivy-success.png) | CI workflow with Docker build and Trivy |

### Docker Hub and Deployment

| Screenshot | Description |
|---|---|
| ![Docker Hub Image](screenshots/09-dockerhub-image-published.png) | Published Docker Hub image |
| ![Automated Push](screenshots/10-dockerhub-automated-push.png) | Automated image publishing |
| ![Local Deployment](screenshots/11-local-deployment-success.png) | Local Docker deployment |
| ![Health Check Success](screenshots/12-health-check-success.png) | Local deployment health check |
| ![Docker Compose](screenshots/13-docker-compose-deployment.png) | Docker Compose deployment |
| ![Compose Health Check](screenshots/14-docker-compose-health-check.png) | Docker Compose health verification |

## Repository Structure

```text
cicd-pipeline-github-actions-docker/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app/
│   ├── __init__.py
│   └── app.py
│
├── tests/
│   └── test_app.py
│
├── deployment/
│   └── docker-compose.yml
│
├── screenshots/
│   ├── 01-application-homepage.png
│   ├── 02-pytest-results.png
│   ├── 03-health-check-success.png
│   ├── 04-github-actions-ci-success.png
│   ├── 05-Docker-Health-Check.png
│   ├── 06-trivy-security-scan.png
│   ├── 07-trivy-initial-security-scan.png
│   ├── 08-github-actions-trivy-success.png
│   ├── 09-dockerhub-image-published.png
│   ├── 10-dockerhub-automated-push.png
│   ├── 11-local-deployment-success.png
│   ├── 12-health-check-success.png
│   ├── 13-docker-compose-deployment.png
│   └── 14-docker-compose-health-check.png
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Security Practices

- Docker Hub credentials are stored using GitHub Actions Secrets.
- Credentials are not hardcoded in application files.
- The Docker image uses a non-root application user.
- Trivy is integrated into the CI pipeline for vulnerability scanning.
- A lightweight base image is used to reduce unnecessary image content.

## Key Outcomes

- Implemented automated Python code-quality checks.
- Integrated automated application testing into GitHub Actions.
- Built Docker images automatically through CI.
- Integrated Trivy container security scanning.
- Configured automated Docker Hub image publishing.
- Successfully pulled and deployed the published image locally.
- Deployed the application using Docker Compose.
- Verified the application through its health-check endpoint.

## Future Improvements

- Add version-based Docker image tagging.
- Pin third-party GitHub Actions to verified commit SHAs.
- Configure security scans to fail the pipeline for selected critical findings.
- Add deployment notifications.
- Introduce a cloud-based deployment stage in a future iteration.

## Author

**Misba Banu Jakati**  
Computer Science Engineering Graduate | DevOps & AWS Cloud Enthusiast

**Project:** CI/CD Pipeline Automation with GitHub Actions & Docker

**Docker Hub:**  
https://hub.docker.com/r/misbahbanu64/cicd-pipeline-app

---

*This project was developed as a hands-on DevOps learning project to understand CI/CD automation, containerization, image security scanning, container registry integration, and local deployment.*
