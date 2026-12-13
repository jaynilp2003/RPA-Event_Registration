import re
from datetime import datetime, timezone


def register(records, logs, name, email, exception=False, enabled=True, capacity=2):
    name, email = name.strip(), email.strip().lower()
    if not enabled:
        result = 'Paused'
    elif not name or not re.fullmatch(r'[^\s@]+@example\.com', email):
        result = 'Invalid input'
    elif any(r['email'] == email for r in records):
        result = 'Duplicate'
    elif exception:
        result = 'Human review'
    elif sum(r['status'] == 'Confirmed' for r in records) >= capacity:
        result = 'Waitlisted'
    else:
        result = 'Confirmed'
    if result in ('Confirmed', 'Waitlisted', 'Human review'):
        records.append({'name': name, 'email': email, 'status': result})
    logs.append({'time': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'action': 'Registration', 'result': result})
    return result


def review(records, logs, email, approve, enabled=True, capacity=2):
    record = next((r for r in records if r['email'] == email and r['status'] == 'Human review'), None)
    if not enabled:
        result = 'Paused'
    elif record is None:
        result = 'No pending record'
    else:
        if not approve:
            result = 'Declined by reviewer'
        elif sum(r['status'] == 'Confirmed' for r in records) >= capacity:
            result = 'Waitlisted'
        else:
            result = 'Confirmed'
        record['status'] = result
    logs.append({'time': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'action': 'Manual review', 'result': result})
    return result
