
# Configuration

All settings that differ between machines are stored in environment variables instead of being hardcoded in the application.

## The files

- `.env` contains the real configuration values. It is not committed to Git because it can contain secrets.
- `.env.example` is committed to Git. It documents the required variables using placeholder values.

## Environment variables

- `POSTGRES_PASSWORD`: The password of the PostgreSQL database user `siem`. Docker Compose uses this variable to configure the database and to build the `DATABASE_URL` used by the application.

## First start on a new machine

1. Copy `.env.example` to `.env`.
2. Replace `change-me` with a secure password. Use letters, numbers and hyphens.
3. Start the application:

   `docker compose up -d`

4. Open `http://localhost:8080`.

## Database persistence

The application connects to PostgreSQL using the Docker Compose service name `db` on port `5432`, not `localhost`.

PostgreSQL stores its data in a named Docker volume. The data survives `docker compose down` and a subsequent `docker compose up -d`.

Changing the database password in `.env` does not automatically change the password of an already initialized database.

**Warning:** `docker compose down -v` deletes the database volume and all data stored in it.
