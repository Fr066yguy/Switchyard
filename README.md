# SWITCHYARD

**A plugin-powered workflow automation platform with its own scripting language.**

SWITCHYARD is an extensible automation platform built around **SwitchScript**, a custom language for defining and executing workflows.

The goal is to create a flexible system where functionality is provided through plugins, allowing the core engine to stay lightweight and extensible.

## Features

- **Custom scripting language** — Write workflows using `.sw` files.
- **Plugin architecture** — Extend SWITCHYARD with independently developed plugins.
- **Instruction registration** — Plugins can register their own SwitchScript instructions.
- **Workflow execution** — Execute scripts through the SWITCHYARD engine.
- **Terminal interface** — Interact with SWITCHYARD through its command-line interface.

## Example

```text
SWITCH "My First Workflow"
    TASK "Introduction"
        PRINT "Hello, SWITCHYARD!"
        WAIT 2
        PRINT "Workflow complete!"
    END TASK
END SWITCH
```

*Example syntax; available instructions depend on installed plugins.*

## Getting Started

### Requirements

- Python 3.10+
- No external dependencies required for the basic implementation.

### Installation

Clone the repository:

```bash
git clone https://github.com/Fr066yguy/Switchyard.git
cd Switchyard
```

Start SWITCHYARD:

```bash
python main.py
```

## Project Structure

```text
SWITCHYARD/
├── main.py
├── core/
│   ├── plugin_api.py
│   ├── plugin_manager.py
│   └── interpreter.py
├── switchscript/
│   ├── lexer.py
│   ├── parser.py
│   ├── tokens.py
│   └── errors.py
└── plugins/
    ├── print/
    │   ├── plugin.py
    │   └── manifest.json
    └── wait/
        ├── plugin.py
        └── manifest.json
```

## Creating Plugins

One of SWITCHYARD's main features is its plugin system. Plugins can add new instructions to SwitchScript without requiring changes to the core engine.

### 1. Create a plugin folder

Inside the `plugins/` directory, create a folder for your plugin.

For example:

```text
plugins/
└── greet/
    ├── plugin.py
    └── manifest.json
```

### 2. Create the manifest

Create `manifest.json`:

```json
{
    "name": "GREET",
    "version": "1.0.0",
    "description": "Adds a GREET instruction",
    "author": "Your Name"
}
```

The manifest describes your plugin.

### 3. Write the plugin

Create `plugin.py`:

```python
def execute_greet(context, arguments):
    if len(arguments) != 1:
        raise ValueError("GREET requires exactly one argument.")

    name = arguments[0]
    print(f"Hello, {name}!")


def register(api):
    api.register_instruction("GREET", execute_greet)
```

### 4. Understand the plugin API

Every plugin needs a `register(api)` function.

The API provides:

| Method | Description |
|---|---|
| `register_instruction(name, function)` | Registers a new instruction |
| `get_instruction(name)` | Retrieves an instruction |
| `list_instructions()` | Lists registered instructions |
| `unregister_instruction(name)` | Removes an instruction |

Instruction handlers receive two arguments:

- `context` — Execution context supplied by the engine.
- `arguments` — Arguments passed to the instruction.

### 5. Use your instruction

Once your plugin is loaded and the instruction is supported by the SwitchScript parser, you can use it in a workflow:

```text
SWITCH "Greeting Workflow"
    TASK "Greetings"
        GREET "World"
    END TASK
END SWITCH
```

**Important:** The current parser may still need to be extended to recognize custom plugin instructions. Registering an instruction alone does not automatically make the parser understand its syntax.

### Plugin security

Plugins execute Python code inside the SWITCHYARD process. Only install plugins from sources you trust.

## Development Status

SWITCHYARD is actively being developed. Features, language syntax, plugin APIs, and project structure may change.

## License

No license has been specified yet. All rights reserved unless a license is added to this repository.

---

**Built by Fr066yguy.**
