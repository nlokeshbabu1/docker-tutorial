# Docker Networking: Connect Flask to PostgreSQL

A user-defined bridge network lets containers resolve each other by container name. Put the Flask app and PostgreSQL on the same network, then use the PostgreSQL container name as `DB_HOST`.

## Build the Flask image

Run from the repository root:

```bash
docker build -t flask-docker-app ./first-docker-file
```

## Create a network and start PostgreSQL

```bash
docker network create flask-net

docker run -d \
  --name postgres-db \
  --network flask-net \
  -e POSTGRES_USER=admin \
  -e POSTGRES_PASSWORD=admin123 \
  -e POSTGRES_DB=testdb \
  -v flask-pgdata:/var/lib/postgresql/data \
  postgres:16
```

If `postgres-db` is already running on another network, connect it instead of creating another database container:

```bash
docker network connect flask-net postgres-db
```

## Start Flask on the same network

```bash
docker run -d \
  --name flask-container \
  --network flask-net \
  -p 5000:5000 \
  -e DB_HOST=postgres-db \
  -e DB_PORT=5432 \
  -e DB_NAME=testdb \
  -e DB_USER=admin \
  -e DB_PASSWORD=admin123 \
  flask-docker-app
```

The `-p 5000:5000` option publishes Flask to the host; PostgreSQL does not need a published host port for Flask to reach it. From Flask, `postgres-db:5432` is the database address. The `DB_HOST` value is not `localhost`: inside a container, `localhost` refers to that same container.

Check the app and database connection:

```bash
docker ps
docker logs flask-container
curl http://localhost:5000/health
curl http://localhost:5000/db
docker exec postgres-db pg_isready -U admin
```

The database endpoint should return JSON with `"database": "connected"` and the PostgreSQL version. If it reports an error, check that both containers are attached to `flask-net`, PostgreSQL is ready, and the database environment values match.

## Inspect and clean up

```bash
docker network ls
docker network inspect flask-net
```

Remove containers before removing their network:

```bash
docker stop flask-container postgres-db
docker rm flask-container postgres-db
docker network rm flask-net
```

The network is separate from the named database volume. Removing the containers or network does not remove `flask-pgdata`; see [the volume guide](DOCKER_VOLUMES.md) for volume cleanup.