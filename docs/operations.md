# Operations Guide

## Starting the application

From the repository root, run:

    docker compose up -d --build

Check the service status:

    docker compose ps -a

The application is available at:

    http://localhost:8080

## Viewing logs

View application logs:

    docker compose logs app

View database logs:

    docker compose logs db

## Database recovery

Stop the database:

    docker compose stop db

Check the status of both services:

    docker compose ps -a

Restart the database:

    docker compose start db

Check the database logs to confirm it is ready:

    docker compose logs db

## Observed behaviour

During testing:

- The database stopped successfully.
- The application container remained running.
- Restarting the database restored the database service.
- The application successfully processed and displayed a test log entry after recovery.

The `depends_on` setting controls service startup order. It does not guarantee that the database is ready to accept connections.

The `restart: on-failure` policy applies when the application process exits with a failure. It does not automatically restart the application simply because the database is stopped.
