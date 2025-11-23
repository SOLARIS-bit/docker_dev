### Docker Lab: Containerized Flask + MongoDB Application

This repository contains a simple Python Flask web application that connects to a MongoDB database to store and display the most recent user-submitted message. The application is fully containerized using Docker and managed with Docker Compose.

**Application Status: Fully Functional on x86-64 and ARM64/Chromebook Platforms.**

## 🏗️ Architecture Overview

The application runs as two distinct services managed by Docker Compose:

**web Service:** A Python 3.10-based container running the Flask application.

**db Service:** A container running the MongoDB database.

The web service connects to the db service using Docker's internal DNS resolution.

## 🛠️ Key Solutions Implemented (Crostini/ARM64 Fixes)

During development on the ARM64 (Chromebook Crostini) environment, several critical adjustments were required for successful deployment:

1. **MongoDB ARM64 Compatibility**

Newer versions of MongoDB (v4.2.19 and later, including v4.4 and v5.0+) require advanced ARM CPU instructions (ARMv8.2-A) not present on all ARM devices.

*Solution:* The database image was downgraded from mongo:latest to the stable, compatible version: mongo:4.0.

2. **Networking and Port Mapping**

The Flask application was listening on port 4082 inside the container, but the default docker-compose.yml specified port 5000.

*Solution:* The port mapping in docker-compose.yml was corrected to 5000:4082.

3. **Application Networking**

The Flask app was attempting to connect to the database via localhost.

*Solution:* The connection string in app.py was updated to use the Docker Compose service name: MongoClient('db', 27017).

4. **PyMongo Compatibility**

A deprecation error in PyMongo for Cursor.count() was fixed by using the appropriate Python list check: len(list(latest_post)).

## 🚀 How to Run the Application

Prerequisites

Docker and Docker Compose installed.

Final Configuration Files

The final, working configuration is represented in the following files:

docker-compose.yml

This file ensures compatibility and correct port mapping for all environments:

services:
  web:
    image: kenkardashian/dockerexercise:v2 
    # Mapped Host Port 5000 to Container Port 4082
    ports:
      - "5000:4082"
    depends_on:
      - db
    restart: always

  db:
    # Using mongo:4.0 for ARM64 (Chromebook) compatibility
    image: mongo:4.0
    ports:
      - "27017:27017"
    volumes:
      - mongo-data:/data/db

volumes:
  mongo-data:


Execution Steps

Ensure the latest image is built and pushed (after fixing app.py):
```bash
sudo docker build -t kenkardashian/dockerexercise:v2 .
sudo docker push kenkardashian/dockerexercise:v2
```

Clean up previous volumes (important for MongoDB version change):
```bash
sudo docker compose down
sudo docker volume rm docker_dev_mongo-data
```

Start the services in detached mode:

```bash
sudo docker compose up -d
```


Accessing the App

The application should now be accessible in your web browser at:

http://localhost:5000