"""Analysis functions. Owners: rafervi (count_by_event, find_alerts), Lurex225 (top_ips)."""
from collections import Counter


# --- rafervi: feature/count-events ---
def count_by_event(entries):
    """{'FAILED_LOGIN': 5, 'LOGIN_OK': 2}. Empty list gives {}."""
    return dict(Counter(e["event"] for e in entries))


# --- Lurex225: feature/top-ips ---
def top_ips(entries, n=5):
    """[(ip, count), ...] with the most active IP first, at most n rows."""
    return Counter(e["ip"] for e in entries).most_common(n)


# --- rafervi: feature/alerts ---
def find_alerts(entries, threshold=3, high_threshold=5):
    """Alert for every IP with at least `threshold` failed logins.

    The level is HIGH from `high_threshold` failed logins, otherwise MEDIUM.
    """
    failed = Counter(e["ip"] for e in entries if e["event"] == "FAILED_LOGIN")
    alerts = []
    for ip, count in failed.most_common():
        if count >= threshold:
            level = "HIGH" if count >= high_threshold else "MEDIUM"
            alerts.append(f"{level}: {ip} had {count} failed logins")
    return alerts