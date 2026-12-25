# Docker Tutorial for Beginners – From Installation to Networking

A complete hands-on Docker tutorial covering installation, images, containers, Python Flask, Dockerfiles, volumes, PostgreSQL, and Docker networking.

## Table of Contents

- Docker Installation
- Verify Docker Installation
- Basic Docker Commands
- Create Python Flask Application
- Create Dockerfile
- Build Docker Image
- Run Docker Container
- Docker Volumes
- PostgreSQL Database Container
- Docker Networking
- Connect Flask with PostgreSQL
- Troubleshooting
- Cleanup

## 1. Docker Installation

### Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install docker.io -y

sudo systemctl start docker
sudo systemctl enable docker

#To get docker previlages
sudo usermod -aG docker <username>

#Restart the docker service
sudo systemctl restart docker

#now close terminal and open
```

### Windows

Download Docker Desktop:

https://www.docker.com/products/docker-desktop/

Steps:

1. Download Docker Desktop.
2. Install Docker Desktop.
3. Enable WSL 2 if required.
4. Start Docker Desktop.
5. Open PowerShell.

Verify installation:

```powershell
docker version
docker run hello-world
```

### macOS

Download Docker Desktop:

https://www.docker.com/products/docker-desktop/

Steps:

1. Download Docker Desktop.
2. Select the Apple Silicon or Intel version.
3. Install Docker Desktop.
4. Start Docker Desktop.
5. Open Terminal.

Verify installation:

```bash
docker version
docker run hello-world
```

Official installation documentation:

https://docs.docker.com/get-started/get-docker/

## 2. Verify Docker Installation

```bash
docker version
docker info
docker run hello-world
```

## 3. Basic Docker Commands

```bash
# List Docker images
docker images

# List running containers
docker ps

# List all containers
docker ps -a

# Download Nginx image
docker pull nginx

# Run Nginx container
docker run -d -p 8080:80 --name my-nginx nginx

# View container logs
docker logs my-nginx

# Access container terminal
docker exec -it my-nginx sh

# Stop container
docker stop my-nginx

# Start container
docker start my-nginx

# Remove container
docker rm my-nginx

# Remove image
docker rmi nginx
```
# Docker Tutorial for Beginners

A hands-on Docker tutorial with a Python Flask app, PostgreSQL connectivity, persistent storage, and container networking.

## Project files

- [`first-docker-file/`](first-docker-file/) — Flask app, dependencies, and Dockerfile.
- [`DOCKER_VOLUMES.md`](DOCKER_VOLUMES.md) — creating and reusing a named volume with a replacement container.
- [`DOCKER_NETWORKING.md`](DOCKER_NETWORKING.md) — connecting Flask and PostgreSQL on a user-defined network.

## Build and run the Flask app

From the repository root:

```bash
docker build -t flask-docker-app ./first-docker-file
docker run -d --name flask-container -p 5000:5000 flask-docker-app
```

Open <http://localhost:5000> or check <http://localhost:5000/health>. The `/db` endpoint requires PostgreSQL settings and a reachable database; follow [the networking guide](DOCKER_NETWORKING.md) to configure it.
