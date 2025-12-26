# Cloud-Native Backend Platform

This is a production-quality backend service built with Node.js and Express, containerized with Docker, deployed via Kubernetes, and automated with GitLab CI/CD.

## Overview

The platform provides a simple backend with health checks, suitable for cloud-native deployments. It includes monitoring automation and follows DevOps best practices.

## Tech Stack

- Node.js & Express for the backend
- Docker for containerization
- GitLab CI for CI/CD
- Kubernetes for orchestration
- Python for automation scripts

## Local Development

1. Install dependencies: `npm install`
2. Run the app: `npm start`
3. Access at http://localhost:3000

## Building Docker Image

```bash
docker build -t cloud-native-backend .
docker run -p 3000:3000 cloud-native-backend
```

## Kubernetes Deployment

Ensure Minikube is running.

```bash
kubectl apply -f k8s/
kubectl get pods
kubectl get services
```

Access via NodePort: http://&lt;minikube-ip&gt;:30001

## CI/CD Pipeline

The GitLab CI pipeline includes:

- **Lint**: Validates code syntax
- **Build**: Creates Docker image
- **Test**: Runs health checks on the container
- **Deploy**: Applies Kubernetes manifests (demo echo)

## Monitoring

Run the Python health check script:

```bash
pip install requests
python monitoring/health_check.py
```

This checks the /health endpoint every minute and logs status.

## Why This Structure?

- **Separation of Concerns**: Code, infra, and automation in separate folders
- **Best Practices**: Non-root containers, probes, resource limits
- **Scalability**: Replicas, health checks for k8s
- **Automation**: CI/CD for reliable deployments