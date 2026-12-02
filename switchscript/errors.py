
class SwitchScriptError(Exception):
    pass


class LexerError(SwitchScriptError):
    def __init__(self, message, line, column):
        self.message = message
        self.line = line
        self.column = column

        super().__init__(
            f"LEXER ERROR at {line}:{column}: {message}"
        )


class ParserError(SwitchScriptError):
    def __init__(self, message, line, column):
        self.message = message
        self.line = line
        self.column = column

        super().__init__(
            f"PARSER ERROR at {line}:{column}: {message}"
        )


class ExecutionError(SwitchScriptError):
    pass
