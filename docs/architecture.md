
# System Architecture

## Overview

Mini SIEM is a Flask web application that accepts log entries from a browser, processes them, stores valid entries in PostgreSQL, and displays event statistics and alerts.

Docker Compose runs the application and database as separate services on a shared network.

## Architecture diagram

```mermaid
flowchart TB
    B["User's Browser"]
    A["Flask Application Container<br/>Port 8000"]
    P["parser.py<br/>Parse and validate log lines"]
    D["detect.py<br/>Calculate counts, top IPs and alerts"]
    DB["PostgreSQL Container<br/>Service: db<br/>Port 5432"]
    V[("Named Volume<br/>db-data")]

    B <-->|"HTTP: localhost:8080"| A
    A --> P
    P -->|"Valid entries"| A
    A <-->|"Read and write SQL<br/>db:5432"| DB
    DB <-->|"Persistent database files"| V
    A --> D
    D -->|"Statistics and alerts"| A

```
## Components

- **Browser:** Sends log entries to the application and displays the returned results.
- **Flask application:** Receives HTTP requests and coordinates parsing, storage and analysis.
- **parser.py:** Parses log lines and rejects invalid entries.
- **db.py:** Connects to PostgreSQL using the DATABASE_URL environment variable. It creates the entries table and provides functions to save and retrieve entries.
- **detect.py:** Calculates event counts, identifies top source IPs and finds alerts.
- **PostgreSQL:** Stores valid log entries in the entries table.
- **Named volume:** db-data preserves PostgreSQL data beyond the lifetime of an individual database container.

## Network and ports

Docker Compose creates a shared network for the application and database.

The browser accesses the application through localhost:8080. Compose maps host port 8080 to port 8000 inside the Flask container.

The application connects to PostgreSQL using the service name db and port 5432. The connection uses the DATABASE_URL environment variable. Inside the Compose network, db is the database hostname; localhost would refer to the application container itself.

## Startup and restart behaviour

The depends_on setting makes Docker Compose start the database service before starting the application service. It controls startup order, but does not guarantee that PostgreSQL is ready to accept connections.

The application uses restart: on-failure. Docker restarts the application container if its process exits with an error. This setting does not automatically restart the database service.

## Data persistence

PostgreSQL stores its database files in /var/lib/postgresql/data, which is backed by the named volume db-data. This allows stored log entries to remain available when containers are stopped and recreated, as long as the volume is retained.
