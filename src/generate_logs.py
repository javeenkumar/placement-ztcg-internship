# Generate deterministic synthetic authentication/API security events.
import argparse
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE_TIME = datetime(2026, 1, 15, 9, 0, 0, tzinfo=timezone.utc)
USERS = ["alex", "sam", "taylor", "jordan", "casey"]
NORMAL_IPS = ["192.0.2.10", "192.0.2.11", "198.51.100.20"]
PROBE_IPS = ["203.0.113.66", "203.0.113.77"]
RESOURCES = ["profile/1001", "profile/1002", "orders/501", "orders/502"]
AGENTS = [
    "Mozilla/5.0 (X11; Linux x86_64) Chrome/120",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Firefox/121",
    "SyntheticServiceClient/1.0",
]


def make_event(rng, index, timestamp, event_type, source_ip, user, resource,
               method, status, outcome, details):
    return {
        "timestamp": timestamp.isoformat().replace("+00:00", "Z"),
        "event_id": f"evt-{index:06d}",
        "event_type": event_type,
        "source_ip": source_ip,
        "user": user,
        "resource": resource,
        "http_method": method,
        "status_code": status,
        "outcome": outcome,
        "user_agent": rng.choice(AGENTS),
        "details": details,
    }


def generate_events(seed=42, count=300):
    if count < 1:
        raise ValueError("count must be at least 1")
    rng = random.Random(seed)
    events = []
    for i in range(count):
        ts = BASE_TIME + timedelta(seconds=i * 17 + rng.randint(0, 12))
        roll = rng.random()

        if roll < 0.58:
            user = rng.choice(USERS)
            if rng.random() < 0.65:
                event = make_event(
                    rng, i, ts, "auth.login", rng.choice(NORMAL_IPS), user,
                    "/login", "POST", 200, "success", {"mfa": "passed"}
                )
            else:
                event = make_event(
                    rng, i, ts, "api.request", rng.choice(NORMAL_IPS), user,
                    rng.choice(RESOURCES), "GET", 200, "success",
                    {"latency_ms": rng.randint(18, 240)}
                )
        elif roll < 0.78:
            event = make_event(
                rng, i, ts, "auth.login.failure", rng.choice(PROBE_IPS),
                rng.choice(USERS + ["unknown-user"]), "/login", "POST", 401,
                "failure", {"reason": rng.choice(
                    ["invalid_password", "unknown_account", "mfa_failed"]
                )}
            )
        elif roll < 0.93:
            event = make_event(
                rng, i, ts, "api.authorization.denied", rng.choice(PROBE_IPS),
                rng.choice(USERS), rng.choice(RESOURCES), "GET", 403, "denied",
                {"pattern": "idor_style_object_reference_probe",
                 "authorization": "object_owner_mismatch"}
            )
        else:
            event = make_event(
                rng, i, ts, "api.rate_limit", rng.choice(PROBE_IPS),
                rng.choice(USERS), "/api/v1/search", "GET", 429, "throttled",
                {"limit": 60, "window_seconds": 60}
            )
        events.append(event)
    return events


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--count", type=int, default=300)
    parser.add_argument("--output", type=Path,
                        default=Path("output/security-events.jsonl"))
    args = parser.parse_args()
    events = generate_events(args.seed, args.count)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as handle:
        for event in events:
            handle.write(json.dumps(event, sort_keys=True) + "\n")
    print(f"Wrote {len(events)} synthetic events to {args.output}")


if __name__ == "__main__":
    main()
