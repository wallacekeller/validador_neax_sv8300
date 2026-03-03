from validators.base_validator import BaseValidator

class WakeUpValidator(BaseValidator):

    def validate(self, message):
        errors = self.validate_common(message)

        if message.feature != "52":
            errors.append("Feature inválida para Wake-Up")

        return errors