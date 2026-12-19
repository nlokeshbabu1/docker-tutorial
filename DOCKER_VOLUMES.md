# Docker Volumes: Keep Data When Replacing a Container

A container's writable layer is removed with the container. A **named volume** stores data separately, so a replacement container can use the same files. This example uses PostgreSQL's data directory.

## Create and inspect a volume

```bash
docker volume create flask-pgdata
docker volume ls
docker volume inspect flask-pgdata
```

## Start PostgreSQL with the volume

```bash
docker run -d \
  --name postgres-db \
  -e POSTGRES_USER=admin \
  -e POSTGRES_PASSWORD=admin123 \
  -e POSTGRES_DB=testdb \
  -v flask-pgdata:/var/lib/postgresql/data \
  postgres:16
```

For a real deployment, do not use the example password; supply secrets through an appropriate secret manager or protected environment configuration.

Create sample data:

```bash
docker exec -it postgres-db psql -U admin -d testdb
```

At the `psql` prompt:

```sql
CREATE TABLE students (id SERIAL PRIMARY KEY, name VARCHAR(100));
INSERT INTO students (name) VALUES ('John'), ('David');
SELECT * FROM students;
\q
```

## Reuse the volume with a new container

Stop and remove the old container, but do **not** remove the volume:

```bash
docker stop postgres-db
docker rm postgres-db
```

Create a replacement container using the same volume name and mount path:

```bash
docker run -d \
  --name postgres-db \
  -e POSTGRES_USER=admin \
  -e POSTGRES_PASSWORD=admin123 \
  -e POSTGRES_DB=testdb \
  -v flask-pgdata:/var/lib/postgresql/data \
  postgres:16
```

After PostgreSQL is ready, verify the rows are still there:

```bash
docker exec postgres-db pg_isready -U admin
docker exec postgres-db psql -U admin -d testdb -c 'SELECT * FROM students;'
```

The `-v flask-pgdata:/var/lib/postgresql/data` option attaches the existing named volume to the new container. Keep the database image version compatible with the data directory. Never run two PostgreSQL containers against the same data volume at the same time.

## Remove a volume only when its data is no longer needed

```bash
docker volume rm flask-pgdata
```

Removing the volume permanently deletes the stored database files. `docker volume prune` also deletes unused volumes, so inspect what will be affected before using it.
