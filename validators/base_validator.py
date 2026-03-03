class BaseValidator:

    def validate_common(self, message):
        errors = []

        if message.entry != "L":
            errors.append("Entry deve ser 'L'")

        if not message.counter.isdigit():
            errors.append("Counter deve ser numérico")

        station_clean = message.station.strip()

        if len(message.station) != 6:
            errors.append("Byte 8-13: Station deve ter exatamente 6 bytes")

        elif not all(c.isdigit() or c == " " for c in message.station):
            errors.append("Byte 8-13: Station deve conter apenas dígitos ou espaço")

        return errors