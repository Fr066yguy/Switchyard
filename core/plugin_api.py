
class PluginAPI:
    def __init__(self):
        self.instructions = {}

    def register_instruction(self, name, function):
        if not isinstance(name, str):
            raise TypeError("Instruction name must be a string.")

        if not callable(function):
            raise TypeError("Instruction handler must be callable.")

        name = name.upper()

        if not name.isidentifier():
            raise ValueError(f"Invalid instruction name: {name}")

        if name in self.instructions:
            raise ValueError(
                f"Instruction '{name}' is already registered."
            )

        self.instructions[name] = function

    def get_instruction(self, name):
        return self.instructions.get(name.upper())

    def list_instructions(self):
        return sorted(self.instructions.keys())

    def execute_instruction(self, name, context, arguments):
        function = self.get_instruction(name)

        if function is None:
            raise LookupError(
                f"Unknown instruction: {name}"
            )

        return function(context, arguments)

    def unregister_instruction(self, name):
        name = name.upper()

        if name not in self.instructions:
            return False

        del self.instructions[name]
        return True
