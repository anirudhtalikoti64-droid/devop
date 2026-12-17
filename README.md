\# Automated Docker Container Security Scanner Using a CI/CD Pipeline



\## 1. Project Overview



This project implements an automated Docker container security scanning system integrated with a CI/CD pipeline. It uses Trivy to identify vulnerabilities in Docker images and GitHub Actions to automate testing, security scanning, image publishing, and deployment checks.



\## 2. Project Objectives



\- Automate Docker image vulnerability scanning.

\- Detect security vulnerabilities using Trivy.

\- Automate application testing through GitHub Actions.

\- Build and publish Docker images to GitHub Container Registry (GHCR).

\- Monitor application performance using Prometheus and Grafana.

\- Perform staging and production deployment health checks.



\## 3. Technologies Used



| Technology | Purpose |

|---|---|

| Docker | Containerization |

| Trivy | Vulnerability scanning |

| GitHub Actions | CI/CD automation |

| GitHub Container Registry | Docker image storage |

| Python | Application development |

| Flask | Web application |

| Gunicorn | Application server |

| Prometheus | Metrics monitoring |

| Grafana | Monitoring dashboards |

| Git and GitHub | Version control |



\## 4. System Workflow



1\. Developer pushes code to GitHub.

2\. GitHub Actions starts the CI/CD workflow.

3\. Gitleaks checks for exposed secrets.

4\. Hadolint checks Dockerfile quality.

5\. Automated tests execute.

6\. Docker image is built.

7\. Trivy scans the image for vulnerabilities.

8\. The image is published to GHCR.

9\. Staging deployment and health checks execute.

10\. Production deployment and health checks execute after approval.



\## 5. Security Features



\- Automated vulnerability scanning.

\- Detection of critical and high-severity vulnerabilities.

\- Secret detection using Gitleaks.

\- Dockerfile linting using Hadolint.

\- Non-root container execution.

\- Docker image security updates.



\## 6. Monitoring



Prometheus collects application metrics, while Grafana provides visual dashboards for monitoring application performance and availability.



Local monitoring URLs:



\- Application dashboard: http://localhost:5002

\- Application health endpoint: http://localhost:5002/health

\- Prometheus: http://localhost:9090

\- Grafana: http://localhost:3000



\## 7. Running the Project



Build the Docker image:



```bash

docker build -t scanner-dashboard .

```



Run the container:



```bash

docker run -d --name scanner-dashboard -p 5000:5000 scanner-dashboard

```



Check application health:



```bash

curl http://localhost:5000/health

```



\## 8. CI/CD Pipeline Result



The GitHub Actions workflow completed successfully.



The following jobs passed:



\- Secrets and lint checks

\- Automated tests

\- Trivy image vulnerability scan

\- Docker image publishing to GHCR

\- Staging deployment checks

\- Production deployment checks



\## 9. Conclusion



The project demonstrates how Docker security scanning can be integrated into an automated CI/CD pipeline. It combines vulnerability detection, automated testing, container publishing, deployment checks, and application monitoring to improve the security and reliability of containerized applications.



\## 10. Future Enhancements



\- Kubernetes deployment.

\- Automated vulnerability notifications.

\- Advanced security reporting.

\- Continuous production monitoring.

\- Automated rollback and recovery mechanisms.

