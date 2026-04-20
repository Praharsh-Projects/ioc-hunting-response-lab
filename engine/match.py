from __future__ import annotations


def field_candidates(event: dict) -> set[str]:
    values = set()
    for key in ("src_ip", "dest_ip", "username", "domain", "file_hash", "process_name"):
        value = event.get(key)
        if value:
            values.add(str(value))
    message = event.get("message", "")
    if message:
        values.add(str(message))
    return values


def match_iocs(iocs: list[dict], logs: list[dict]) -> list[dict]:
    findings: list[dict] = []
    for event in logs:
        candidates = field_candidates(event)
        text_blob = " ".join(candidates).lower()
        for ioc in iocs:
            ioc_value = str(ioc["value"])
            if ioc_value in candidates or ioc_value.lower() in text_blob:
                findings.append(
                    {
                        "event_id": event["id"],
                        "event_type": event["event_type"],
                        "ioc_id": ioc["id"],
                        "ioc_type": ioc["type"],
                        "ioc_value": ioc_value,
                        "source": ioc["source"],
                        "asset": event.get("asset", "unknown"),
                        "message": event.get("message", ""),
                    }
                )
    return findings

