from dataclasses import dataclass
from typing import List

@dataclass
class PMSMessage:
    raw: str
    sa: str
    ua: str
    entry: str
    feature: str
    counter: str
    function: str
    station: str

@dataclass
class ValidationResult:
    message: PMSMessage
    errors: List[str]

    @property
    def is_valid(self):
        return len(self.errors) == 0