from domain.models import PMSMessage

def parse(raw: str) -> PMSMessage:
    raw = raw.strip()

    return PMSMessage(
        raw=raw,
        sa=raw[0:1],
        ua=raw[1:2],
        entry=raw[2:3],
        feature=raw[3:5],
        counter=raw[5:7],
        function=raw[7:8],
        station=raw[8:14]
    )