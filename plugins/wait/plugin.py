
import time


def execute_wait(context, arguments):
    if len(arguments) != 1:
        raise ValueError("WAIT requires exactly one argument.")

    seconds = arguments[0]

    if not isinstance(seconds, int) or seconds < 0:
        raise ValueError("WAIT requires a non-negative integer.")

    print(f"[WAIT] Sleeping for {seconds} seconds...")
    time.sleep(seconds)
    print("[WAIT COMPLETE]")


def register(api):
    api.register_instruction("WAIT", execute_wait)
