from validators.base_validator import BaseValidator

class CheckOutValidator(BaseValidator):

    def validate(self, message):
        errors = self.validate_common(message)

        if message.feature != "56":
            errors.append("Feature inválida para Check-Out")

        if message.function not in ["1"]:
            errors.append("Function inválida para Check-Out")

        return errors