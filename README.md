# Flask DevOps Demo

Simple Flask app containerized with Docker.

## Features
- REST API (/ and /health)
- Dockerized deployment
- Ready for CI/CD

## Run locally
docker build -t flask-demo .
docker run -p 5000:5000 flask-demo