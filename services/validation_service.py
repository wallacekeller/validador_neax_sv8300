from parser.parser import parse
from domain.models import ValidationResult
from domain.features import FEATURES

from validators.checkin import CheckInValidator
from validators.checkout import CheckOutValidator
from validators.wakeup import WakeUpValidator
from validators.restriction import RestrictionValidator
from validators.message_waiting import MessageWaitingValidator
from validators.room_status import RoomStatusValidator

def validate_message(raw: str) -> ValidationResult:

    message = parse(raw)

    validator_map = {
        "16": CheckInValidator(),
        "56": CheckOutValidator(),
        "52": WakeUpValidator(),
        "53": RestrictionValidator(),
        "54": MessageWaitingValidator(),
        "55": RoomStatusValidator(),
    }

    validator = validator_map.get(message.feature)

    if not validator:
        return ValidationResult(message, ["Feature não suportada"])

    errors = validator.validate(message)

    return ValidationResult(message, errors)