
import importlib.util
import json
from pathlib import Path

from core.plugin_api import PluginAPI


class PluginManager:
    def __init__(self, plugin_directory="plugins"):
        self.plugin_directory = Path(plugin_directory)
        self.api = PluginAPI()
        self.loaded_plugins = {}

    def discover_plugins(self):
        if not self.plugin_directory.exists():
            self.plugin_directory.mkdir(parents=True)
            return []

        return [
            path for path in self.plugin_directory.iterdir()
            if path.is_dir() and (path / "plugin.py").is_file()
        ]

    def load_plugin(self, plugin_path):
        plugin_file = plugin_path / "plugin.py"
        manifest_file = plugin_path / "manifest.json"

        if not manifest_file.is_file():
            raise FileNotFoundError(
                f"Missing manifest.json in {plugin_path}"
            )

        with manifest_file.open("r", encoding="utf-8") as file:
            manifest = json.load(file)

        name = manifest.get("name")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Plugin manifest needs a valid name.")

        if name in self.loaded_plugins:
            raise ValueError(f"Plugin '{name}' is already loaded.")

        spec = importlib.util.spec_from_file_location(
            f"switchyard_plugin_{plugin_path.name}",
            plugin_file
        )

        if spec is None or spec.loader is None:
            raise ImportError(f"Could not load plugin: {plugin_path}")

        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        register = getattr(module, "register", None)

        if not callable(register):
            raise ValueError(
                f"Plugin '{name}' must provide register(api)."
            )

        register(self.api)

        self.loaded_plugins[name] = {
            "manifest": manifest,
            "module": module,
            "path": plugin_path
        }

        return name

    def load_all(self):
        results = []

        for plugin_path in self.discover_plugins():
            try:
                name = self.load_plugin(plugin_path)
                results.append((name, True, None))

            except Exception as error:
                results.append((plugin_path.name, False, str(error)))

        return results

    def list_plugins(self):
        return list(self.loaded_plugins.keys())
