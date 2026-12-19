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
