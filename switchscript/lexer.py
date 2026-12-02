
from .tokens import Token, TokenType
from .errors import LexerError


KEYWORDS = {
    "SWITCH",
    "TASK",
    "END",
    "PRINT",
    "RUN",
    "WAIT",
    "SET",
    "IF",
    "ELSE",
}


class Lexer:
    def __init__(self, source):
        self.source = source
        self.position = 0
        self.line = 1
        self.column = 1
        self.tokens = []

    def current(self):
        if self.position >= len(self.source):
            return None
        return self.source[self.position]

    def advance(self):
        char = self.current()

        if char is None:
            return None

        self.position += 1

        if char == "\n":
            self.line += 1
            self.column = 1
        else:
            self.column += 1

        return char

    def tokenize(self):
        while self.current() is not None:
            char = self.current()

            # Ignore whitespace
            if char.isspace():
                self.advance()
                continue

            # Comments: - { comment } -
            if self.source.startswith("- {", self.position):
                self.skip_comment()
                continue

            start_line = self.line
            start_column = self.column

            # Words: keywords and identifiers
            if char.isalpha() or char == "_":
                self.read_word(start_line, start_column)

            # Numbers
            elif char.isdigit():
                self.read_number(start_line, start_column)

            # Strings
            elif char == '"':
                self.read_string(start_line, start_column)

            # Symbols
            else:
                self.tokens.append(
                    Token(
                        TokenType.SYMBOL,
                        char,
                        start_line,
                        start_column
                    )
                )
                self.advance()

        # End of file
        self.tokens.append(
            Token(
                TokenType.EOF,
                "",
                self.line,
                self.column
            )
        )

        return self.tokens

    def read_word(self, line, column):
        start = self.position

        while self.current() is not None:
            char = self.current()

            if not (char.isalnum() or char == "_"):
                break

            self.advance()

        value = self.source[start:self.position]

        token_type = (
            TokenType.KEYWORD
            if value in KEYWORDS
            else TokenType.IDENTIFIER
        )

        self.tokens.append(
            Token(token_type, value, line, column)
        )

    def read_number(self, line, column):
        start = self.position

        while self.current() is not None:
            if not self.current().isdigit():
                break
            self.advance()

        value = self.source[start:self.position]

        self.tokens.append(
            Token(TokenType.NUMBER, value, line, column)
        )

    def read_string(self, line, column):
        self.advance()
        chars = []

        while self.current() is not None:
            char = self.current()

            if char == '"':
                self.advance()

                self.tokens.append(
                    Token(
                        TokenType.STRING,
                        "".join(chars),
                        line,
                        column
                    )
                )
                return

            if char == "\n":
                raise LexerError(
                    "Unterminated string literal",
                    line,
                    column
                )

            if char == "\\":
                self.advance()
                escaped = self.current()

                if escaped is None:
                    break

                translations = {
                    "n": "\n",
                    "t": "\t",
                    '"': '"',
                    "\\": "\\"
                }

                chars.append(
                    translations.get(escaped, escaped)
                )
                self.advance()
                continue

            chars.append(char)
            self.advance()

        raise LexerError(
            "Unterminated string literal",
            line,
            column
        )

    def skip_comment(self):
        start_line = self.line
        start_column = self.column

        # Skip opening "- {"
        self.advance()
        self.advance()
        self.advance()

        while self.current() is not None:
            if self.source.startswith("} -", self.position):
                # Skip closing "} -"
                self.advance()
                self.advance()
                self.advance()
                return

            self.advance()

        raise LexerError(
            "Unterminated comment",
            start_line,
            start_column
        )
