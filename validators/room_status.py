from validators.base_validator import BaseValidator

class RoomStatusValidator(BaseValidator):

    def validate(self, message):
        errors = self.validate_common(message)

        if message.feature != "55":
            errors.append("Feature inválida para Room Status")

        return errors