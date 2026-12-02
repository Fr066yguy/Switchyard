
class Interpreter:
    def __init__(self, plugin_api):
        self.plugin_api = plugin_api

    def execute(self, program):
        print()
        print("=" * 35)
        print(f" SWITCH: {program.name}")
        print("=" * 35)

        for task in program.tasks:
            self.execute_task(task)

        print()
        print("=" * 35)
        print(f" WORKFLOW COMPLETE: {program.name}")
        print("=" * 35)

    def execute_task(self, task):
        print(f"\n[TASK] {task.name}")

        for statement in task.statements:
            self.execute_statement(statement)

        print(f"[TASK COMPLETE] {task.name}")

    def execute_statement(self, statement):
        instruction = statement.__class__.__name__

        if instruction == "PrintStatement":
            self.plugin_api.execute_instruction(
                "PRINT",
                None,
                [statement.value]
            )

        elif instruction == "WaitStatement":
            self.plugin_api.execute_instruction(
                "WAIT",
                None,
                [statement.seconds]
            )

        else:
            raise RuntimeError(
                f"Unsupported statement: {instruction}"
            )
