from validators.base_validator import BaseValidator

class MessageWaitingValidator(BaseValidator):

    def validate(self, message):
        errors = self.validate_common(message)

        if message.feature != "54":
            errors.append("Feature inválida para Message Waiting")

        return errors