from validators.base_validator import BaseValidator

class CheckInValidator(BaseValidator):

    def validate(self, message):
        errors = self.validate_common(message)

        if message.feature != "16":
            errors.append("Feature inválida para Check-In")

        if message.function not in ["1", "2", "5", "6"]:
            errors.append("Function inválida para Check-In")

        return errors