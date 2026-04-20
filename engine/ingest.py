from __future__ import annotations

import json
from pathlib import Path


def load_json_dir(path: str | Path) -> list[dict]:
    payloads: list[dict] = []
    for item in sorted(Path(path).glob("*.json")):
        payload = json.loads(item.read_text(encoding="utf-8"))
        if isinstance(payload, list):
            payloads.extend(payload)
        else:
            payloads.append(payload)
    return payloads


def load_iocs(ioc_dir: str | Path) -> list[dict]:
    return load_json_dir(ioc_dir)


def load_logs(log_dir: str | Path) -> list[dict]:
    return load_json_dir(log_dir)

