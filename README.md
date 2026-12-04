
# TaskFlow - DevOps Mini Project

TaskFlow is a simple task management web application
developed using Python Flask and SQLite.

## Features
- Create tasks
- View tasks
- Mark tasks as completed
- Delete tasks
- Application health endpoint
- Prometheus metrics endpoint

## Technology Stack
- Python
- Flask
- SQLite
- Docker
- Git
- GitHub

## Run Locally

Install dependencies:

pip install -r requirements.txt

Start application:

python app.py

Open http://localhost:5000

## Docker Deployment

Build image:

docker build -t taskflow:1.0 .

Run container:

docker run -d -p 5000:5000 --name taskflow-container taskflow:1.0

## Monitoring Endpoints

Health: /health

Metrics: /metrics

## Project
TaskFlow - End-to-End DevOps Mini Project
