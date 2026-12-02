
from dataclasses import dataclass

from .tokens import TokenType
from .errors import ParserError


@dataclass
class PrintStatement:
    value: str
    line: int


@dataclass
class WaitStatement:
    seconds: int
    line: int


@dataclass
class Task:
    name: str
    statements: list
    line: int


@dataclass
class Program:
    name: str
    tasks: list


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current(self):
        if self.position >= len(self.tokens):
            return self.tokens[-1]
        return self.tokens[self.position]

    def advance(self):
        token = self.current()
        self.position += 1
        return token

    def expect(self, token_type, value=None):
        token = self.current()

        if token.type != token_type:
            raise ParserError(
                f"Expected {token_type.name}, got {token.type.name}",
                token.line,
                token.column
            )

        if value is not None and token.value != value:
            raise ParserError(
                f"Expected '{value}', got '{token.value}'",
                token.line,
                token.column
            )

        return self.advance()

    def parse(self):
        self.expect(TokenType.KEYWORD, "SWITCH")

        name = self.expect(TokenType.STRING).value

        tasks = []

        while self.current().type != TokenType.EOF:
            token = self.current()

            if token.type == TokenType.KEYWORD and token.value == "TASK":
                tasks.append(self.parse_task())

            elif token.type == TokenType.KEYWORD and token.value == "END":
                self.advance()
                self.expect(TokenType.KEYWORD, "SWITCH")
                break

            else:
                raise ParserError(
                    f"Unexpected instruction '{token.value}'",
                    token.line,
                    token.column
                )

        self.expect(TokenType.EOF)

        return Program(name, tasks)

    def parse_task(self):
        task_token = self.expect(TokenType.KEYWORD, "TASK")
        name = self.expect(TokenType.STRING).value

        statements = []

        while True:
            token = self.current()

            if token.type == TokenType.EOF:
                raise ParserError(
                    "Missing END TASK",
                    token.line,
                    token.column
                )

            if token.type == TokenType.KEYWORD and token.value == "END":
                self.advance()
                self.expect(TokenType.KEYWORD, "TASK")
                break

            if token.type == TokenType.KEYWORD and token.value == "PRINT":
                self.advance()

                value = self.expect(TokenType.STRING)

                statements.append(
                    PrintStatement(value.value, token.line)
                )

            elif token.type == TokenType.KEYWORD and token.value == "WAIT":
                self.advance()

                value = self.expect(TokenType.NUMBER)

                statements.append(
                    WaitStatement(int(value.value), token.line)
                )

            else:
                raise ParserError(
                    f"Unknown or invalid instruction '{token.value}'",
                    token.line,
                    token.column
                )

        return Task(name, statements, task_token.line)
