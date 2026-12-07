import re

REGEXP = (
    r'\[\s*\d+\]\s+'
    r'(\d+\.\d+-\d+\.\d+)\s+sec\s+'
    r'(\d+(?:\.\d+)?)\s+([KMG]?)Bytes\s+'
    r'(\d+(?:\.\d+)?)\s+([KMG]?)bits/sec\s+'
    r'(\d+)\s+'
    r'(\d+(?:\.\d+)?)\s+[KMG]?Bytes'
)

KEYS = ('Interval', 'Transfer', 'Bitrate', 'Retr', 'Cwnd')


def _to_mega(value: float, unit: str, base: int = 1024) -> float:
    if unit == 'G':
        return round(value * base, 2)
    if unit == 'K':
        return round(value / base, 4)
    if unit == '':
        return round(value / (base * base), 6)
    return value


def parser(stdout: str) -> list[dict]:
    parsed_intervals = []
    for line in stdout.splitlines():
        if 'sender' in line or 'receiver' in line:
            continue
        match = re.search(REGEXP, line)
        if match:
            transfer_mb = _to_mega(float(match.group(2)), match.group(3), 1024)
            bitrate_mbps = _to_mega(float(match.group(4)), match.group(5), 1000)
            row = {
                KEYS[0]: match.group(1),
                KEYS[1]: transfer_mb,
                KEYS[2]: bitrate_mbps,
                KEYS[3]: float(match.group(6)),
                KEYS[4]: float(match.group(7)),
            }
            parsed_intervals.append(row)
    return parsed_intervals
