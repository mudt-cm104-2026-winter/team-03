# Mini-SIEM Log Format

## 1. Overview

The Mini-SIEM application accepts log entries as text. Each entry must follow a specific format so that the application can parse and store it correctly.

## 2. Log Entry Structure

Each log entry contains five space-separated fields:

```text
YYYY-MM-DD HH:MM:SS IP_ADDRESS EVENT_TYPE USER
```

Example:

```text
2026-11-09 10:15:02 192.0.2.10 FAILED_LOGIN admin
```

## 3. Field Description
| Field | Description | Expected format |
|---|---|---|
| Timestamp | Date and time of the event | YYYY-MM-DD HH:MM:SS |
| IP address | Address associated with the event | Valid IPv4 or IPv6 address |
| Event type | Type of security event | Uppercase letters and underscores |
| User | Account associated with the event | One non-whitespace value |

### Timestamp

Consists of a date (`YYYY-MM-DD`) and time (`HH:MM:SS`).

### IP address

Must be a valid IPv4 or IPv6 address.

### Event type

Must contain only uppercase letters and underscores, starting with an uppercase letter. Digits are not allowed.

### User

Identifies the account associated with the event. It must be one non-whitespace value.

## 4. Parsing and Validation

The application uses the `parse_line()` function in `parser.py`.

The parser:
- Splits each log entry into five fields.
- Validates the timestamp.
- Checks whether the IP address is valid.
- Checks the event type format.
- Rejects entries that do not meet the requirements.

Invalid entries return `None` instead of raising an exception.

## 5. Storage

Valid entries are stored in an SQLite database using `db.py`.

The database contains an `entries` table:
| Column | Description |
|---|---|
| id | Automatically generated unique identifier |
| timestamp | Event date and time |
| ip | IP address |
| event | Event type |
| user | Associated account |

The application uses parameterized SQL queries when inserting entries.

## 6. Application Workflow

1. The user submits log entries through the Flask web interface.
2. The application separates the submitted text into individual lines.
3. Blank lines are ignored.
4. Each non-empty line is passed to `parse_line()`.
5. Invalid entries are discarded.
6. Valid entries are saved in the SQLite database.
7. Stored entries are retrieved for display.

Only valid entries are stored.

## 7. Example of a Valid Log File

```text
2026-11-09 10:15:02 192.0.2.10 FAILED_LOGIN admin
2026-11-09 10:16:30 198.51.100.5 LOGIN user1
2026-11-09 10:18:45 203.0.113.8 LOGOUT user2
```
