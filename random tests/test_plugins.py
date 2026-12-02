from core.plugin_manager import PluginManager

manager = PluginManager()

results = manager.load_all()

print("=== PLUGIN LOADER ===")

for name, success, error in results:
    if success:
        print(f"[LOADED] {name}")
    else:
        print(f"[FAILED] {name}: {error}")

print("\n=== REGISTERED INSTRUCTIONS ===")

for instruction in manager.api.list_instructions():
    print(f" - {instruction}")