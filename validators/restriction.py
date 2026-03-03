from validators.base_validator import BaseValidator

class RestrictionValidator(BaseValidator):

    def validate(self, message):
        errors = self.validate_common(message)

        if message.feature != "53":
            errors.append("Feature inválida para Restriction")

        return errors