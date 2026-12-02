
from pathlib import Path
import sys
from core.plugin_manager import PluginManager
from core.interpreter import Interpreter
from switchscript.lexer import Lexer
from switchscript.parser import Parser
from core.interpreter import Interpreter
from switchscript.errors import (
    LexerError,
    ParserError,
    ExecutionError
)


VERSION = "1.0.0"


class Status:
    def __init__(self):
        self.status = "STANDBY"

    def get_status(self):
        return self.status

    def set_status(self, new_status):
        self.status = new_status


status = Status()

from core.plugin_manager import PluginManager
from core.interpreter import Interpreter

plugin_manager = PluginManager()

def streamwait(text, delay):
    import time as t

    for char in text:
        print(char, end="", flush=True)
        t.sleep(delay)

    print()


def exit_command(args=None):
    status.set_status("SHUTDOWN")
    streamwait("Exiting SWITCHYARD...", 0.05)
    sys.exit(0)


def help_command(args=None):
    streamwait("Available commands:", 0.02)

    for cmd in commands:
        streamwait(f" - {cmd}", 0.02)


def status_command(args=None):
    streamwait(
        f"Current status: {status.get_status()}",
        0.02
    )



def run_command(args=None):
    if not args:
        streamwait("Usage: run <file.sw>", 0.02)
        return

    filepath = Path(args[0])

    if not filepath.is_file():
        streamwait(f"File not found: {filepath}", 0.02)
        return

    if filepath.suffix.lower() != ".sw":
        streamwait("Only .sw files are supported.", 0.02)
        return

    try:
        source = filepath.read_text(encoding="utf-8")

        status.set_status("RUNNING")

        streamwait(f"Loading {filepath}...", 0.01)

        lexer = Lexer(source)
        tokens = lexer.tokenize()

        parser = Parser(tokens)
        program = parser.parse()

        interpreter = Interpreter(plugin_manager.api)
        interpreter.execute(program)

    except (LexerError, ParserError, ExecutionError) as error:
        streamwait(str(error), 0.02)

    except Exception as error:
        streamwait(f"EXECUTION ERROR: {error}", 0.02)

    finally:
        if status.get_status() != "SHUTDOWN":
            status.set_status("STANDBY")


commands = {
    "help": help_command,
    "exit": exit_command,
    "status": status_command,
    "run": run_command
}


def commandline():
    streamwait("Type 'help' for a list of commands.", 0.05)

    while True:
        try:
            command_input = input("> ").strip()
        except (KeyboardInterrupt, EOFError):
            exit_command()

        args = command_input.split()

        if not args:
            continue

        command = args[0].lower()

        if command in commands:
            commands[command](
                args[1:] if len(args) > 1 else None
            )
        else:
            streamwait(f"Unknown command: {command}", 0.05)


def main():
    streamwait("=============================", 0.01)
    streamwait("    Welcome to SWITCHYARD", 0.05)
    streamwait("=============================", 0.01)
    streamwait(f"Ver: {VERSION}", 0.05)
    streamwait(f"STATUS: {status.get_status()}", 0.05)
    print("\n=== PLUGINS ===")

    for name, success, error in plugin_manager.load_all():
        if success:
            print(f"[LOADED] {name}")
        else:
           print(f"[FAILED] {name}: {error}")

    commandline()


if __name__ == "__main__":
    main()
