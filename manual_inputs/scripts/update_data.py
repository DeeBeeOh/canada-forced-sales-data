import json
from datetime import datetime, timezone
from pathlib import Path

DATA_PATH = Path("data/forced-sales.json")

def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Missing {DATA_PATH}")

    with DATA_PATH.open("r", encoding="utf-8") as f:
        payload = json.load(f)

    # Sanity check core structure
    assert "summary" in payload and isinstance(payload["summary"], list), "Invalid summary array"
    assert "files" in payload and isinstance(payload["files"], list), "Invalid files array"

    # Stamp update time
    payload["last_updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    with DATA_PATH.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
        f.write("\n")

    print(f"Validated and updated {DATA_PATH} ({len(payload['summary'])} jurisdictions, {len(payload['files'])} files).")

if __name__ == "__main__":
    main()
