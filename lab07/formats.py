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


def parse_settings(lines: list[str]) -> dict:
    result = {}
    list_key = None

    for raw in lines:
        line = raw.split('#', 1)[0].strip()
        if not line:
            continue

        if line.startswith('- '):
            val = line[2:].strip()
            if list_key is not None:
                if val == 'true' or val == 'yes':
                    val = True
                elif val == 'false' or val == 'no':
                    val = False
                else:
                    try:
                        val = int(val)
                    except ValueError:
                        try:
                            val = float(val.replace(',', '.'))
                        except ValueError:
                            pass
                result[list_key].append(val)
            continue

        if ':' in line:
            key, _, val = line.partition(':')
            key = key.strip()
            val = val.strip()

            if val == '':
                result[key] = []
                list_key = key
            else:
                list_key = None
                if val == 'true' or val == 'yes':
                    val = True
                elif val == 'false' or val == 'no':
                    val = False
                else:
                    try:
                        val = int(val)
                    except ValueError:
                        try:
                            val = float(val.replace(',', '.'))
                        except ValueError:
                            pass
                result[key] = val

    return result


def merge_by_key(rows: list[dict], extra: dict, key: str = 'id') -> list[dict]:
    merged_rows = []

    for row in rows:
        row_key = row.get(key)

        if row_key is not None and row_key in extra:
            merged = dict(extra[row_key])
            merged.update(row)
            merged_rows.append(merged)
        else:
            merged_rows.append(dict(row))

    return merged_rows


def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)