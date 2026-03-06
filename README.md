# Streamlit App on AWS via Docker

A standard Streamlit project configured for containerized deployment on AWS.

## Local Development

If you have Docker Desktop installed, you can simply run:

```bash
docker-compose up --build
```
And open your browser to `http://localhost:8501`. Changes to your code will reflect on reload due to the volume mount in `docker-compose.yml`.

## AWS Deployment Guide

### Option 1: AWS App Runner (Easiest)
AWS App Runner automatically builds and deploys containers to load-balanced instances.

1. Create a repository in **Amazon Elastic Container Registry (ECR)**.
2. Authenticate Docker with ECR:
   ```bash
   aws ecr get-login-password --region <region> | docker login --username AWS --password-stdin <your-account-id>.dkr.ecr.<region>.amazonaws.com
   ```
3. Build and tag your image:
   ```bash
   docker build -t my-streamlit-app .
   docker tag my-streamlit-app:latest <your-account-id>.dkr.ecr.<region>.amazonaws.com/<your-ecr-repo-name>:latest
   ```
4. Push the image:
   ```bash
   docker push <your-account-id>.dkr.ecr.<region>.amazonaws.com/<your-ecr-repo-name>:latest
   ```
5. Go to **AWS App Runner** -> **Create service**.
6. Select **Amazon ECR** as the source, pick your image.
7. Under service settings, map the port to **8501**.
8. Click **Deploy**.

### Option 2: AWS Elastic Beanstalk
1. Initialize Elastic Beanstalk (requires `awsebcli`):
   ```bash
   eb init -p docker streamlit-docker-app
   ```
2. Create the environment and deploy:
   ```bash
   eb create streamlit-docker-env
   ```
   *Elastic Beanstalk will automatically use the `Dockerfile` to build and deploy your app.*

### Option 3: Amazon ECS / Fargate (Most Flexible)
1. Push your Docker image to ECR as shown in Option 1.
2. Go to **Amazon ECS** -> **Task Definitions** -> **Create new Task Definition**.
3. Choose **Fargate**, assign CPU and Memory (e.g., 0.5 vCPU, 1GB RAM).
4. Add a container, pointing to the ECR Image URI, and mapping port **8501**.
5. Create an **ECS Cluster** and run a Service using your Task Definition, exposing it through an Application Load Balancer or setting the public IP.
