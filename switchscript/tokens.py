
from dataclasses import dataclass
from enum import Enum, auto


class TokenType(Enum):
    KEYWORD = auto()
    STRING = auto()
    IDENTIFIER = auto()
    NUMBER = auto()
    SYMBOL = auto()
    EOF = auto()


@dataclass
class Token:
    type: TokenType
    value: str
    line: int
    column: int

    def __repr__(self):
        return (
            f"{self.type.name:<12} "
            f"{self.value:<15} "
            f"{self.line}:{self.column}"
        )
