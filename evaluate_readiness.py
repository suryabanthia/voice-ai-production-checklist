#!/usr/bin/env python3
"""Zero-dependency pre-launch readiness scorer for AI voice agent deployments."""
import json
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("checklist.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    gates = data.get("gates", [])
    crit_failed = [g for g in gates if g.get("critical") and not g.get("passed")]
    passed = [g for g in gates if g.get("passed")]
    print(f"Voice AI Production Readiness: {len(passed)}/{len(gates)} gates passed.")
    if crit_failed:
        print(f"BLOCKED FOR LAUNCH — {len(crit_failed)} critical gate(s) open:")
        for g in crit_failed:
            print(f"  [ ] {g['id']} ({g['category']}): {g['check']}")
        sys.exit(1)
    print("READY FOR CONTROLLED ROLLOUT (start with after-hours or overflow traffic).")


if __name__ == "__main__":
    main()
