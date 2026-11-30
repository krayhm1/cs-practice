import json


def csv_to_records(text: str) -> list[dict]:
    if not text.strip():
        return []

    lines = text.splitlines()
    headers = [h.strip() for h in lines[0].split(',')]

    records = []
    for line in lines[1:]:
        if not line.strip():
            continue

        values = [v.strip() for v in line.split(',')]

        record = {}
        for i in range(len(headers)):
            if i < len(values):
                record[headers[i]] = values[i]
            else:
                record[headers[i]] = ''
        records.append(record)

    return records


