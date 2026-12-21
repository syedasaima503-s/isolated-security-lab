#!/usr/bin/env python3
"""Generate deterministic, synthetic auth/API telemetry. No network access."""
import argparse
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

def build_events(seed: int = 2026, count: int = 120):
    rng = random.Random(seed)
    start = datetime(2026, 1, 1, 12, 0, tzinfo=timezone.utc)
    users = ["user-1001", "user-1002", "user-1003", "service-demo"]
    routes = ["/api/profile", "/api/orders", "/api/health", "/api/settings"]
    events = []

    # Normal baseline: successful sign-ins and ordinary API requests.
    for i in range(count):
        ts = start + timedelta(seconds=i * 17)
        kind = rng.choices(
            ["login_success", "api_request", "login_failure", "idor_probe"],
            weights=[18, 62, 15, 5], k=1
        )[0]
        user = rng.choice(users)
        event = {
            "timestamp": ts.isoformat().replace("+00:00", "Z"),
            "event_type": kind,
            "source_ip": f"192.0.2.{rng.randint(10, 240)}",  # TEST-NET-1
            "user_id": user,
            "method": "GET",
            "path": rng.choice(routes),
            "status": 200,
            "request_id": f"req-{seed}-{i:04d}",
            "synthetic": True,
        }

        if kind == "login_success":
            event.update(method="POST", path="/auth/login", status=200)
        elif kind == "login_failure":
            event.update(method="POST", path="/auth/login",
                         status=401, reason="invalid_credentials")
        elif kind == "idor_probe":
            # A simulated authorization-boundary event; no request is sent.
            event.update(method="GET", path="/api/orders/other-user-demo",
                         status=403, reason="object_ownership_check_denied",
                         target_user_id="user-demo-other")
        else:
            event.update(status=rng.choices([200, 304, 403, 404],
                                           weights=[88, 4, 5, 3], k=1)[0])

        events.append(event)

    return events

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=2026)
    parser.add_argument("--count", type=int, default=120)
    parser.add_argument("--output", type=Path, default=Path("synthetic-logs.jsonl"))
    args = parser.parse_args()
    if args.count < 1 or args.count > 10000:
        parser.error("--count must be between 1 and 10000")
    events = build_events(args.seed, args.count)
    with args.output.open("w", encoding="utf-8", newline="\n") as f:
        for event in events:
            f.write(json.dumps(event, sort_keys=True) + "\n")
    print(f"Wrote {len(events)} synthetic events to {args.output}")

if __name__ == "__main__":
    main()
