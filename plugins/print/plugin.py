def execute_print(context, arguments):
    if len(arguments) != 1:
        raise ValueError("PRINT requires exactly one argument.")

    print(arguments[0])


def register(api):
    api.register_instruction("PRINT", execute_print)